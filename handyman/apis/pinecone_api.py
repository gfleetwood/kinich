'''
pip install pinecone-client

* pinecone: upload and query by namespace and metadata
* pinecone-io/pinecone-python-client/blob/main/README.md
* https://www.pinecone.io/learn/openai-gen-qa/
* pinecone-io/canopy/blob/main/examples/canopy-lib-quickstart.ipynb
* https://www.pinecone.io/learn/series/rag/rerankers/
* https://www.pinecone.io/blog/hybrid-search vector + keyword search
* https://github.com/pinecone-io/examples/blob/master/learn/generation/pinecone-assistant/assistants-ai-demo.ipynb
* https://docs.pinecone.io/guides/assistant/chat-with-assistant
* https://www.pinecone.io/blog/pinecone-assistant-for-all/
* https://www.pinecone.io/blog/pinecone-assistant/
* https://docs.pinecone.io/guides/assistant/understanding-assistant
* https://docs.pinecone.io/guides/get-started/assistant-quickstart
'''

import pinecone, random, openai, time, base64, string, requests
import pandas as pd
from canopy.tokenizer import Tokenizer
from canopy.knowledge_base import KnowledgeBase
from canopy.knowledge_base import list_canopy_indexes
from pinecone import Pinecone, ServerlessSpec
from canopy.models.data_models import Query
from canopy.context_engine import ContextEngine
from os import environ
from canopy.models.data_models import Document
from canopy.tokenizer import Tokenizer
from canopy.knowledge_base import KnowledgeBase
from rapidfuzz import process, fuzz
from pdfminer.high_level import extract_text
from os import environ
from apify_client import ApifyClient
from bs4 import BeautifulSoup

# CREATE

Tokenizer.initialize()
INDEX_NAME = 'test'
kb = KnowledgeBase(index_name = INDEX_NAME)

if not any(name.endswith(INDEX_NAME) for name in list_canopy_indexes()):
    kb.create_canopy_index()
    #kb.create_canopy_index(index_params = {'spec': 'serverless'})

if not any(name.endswith(INDEX_NAME) for name in list_canopy_indexes()):
    #kb.create_canopy_index()
    #kb.create_canopy_index(index_params = {'metric': 'cosine', 'spec': {}})
    kb.create_canopy_index(spec = ServerlessSpec(
        cloud='aws',
        region='us-west-2'
    ), dimension = 1536)

pinecone = Pinecone(api_key = "")

pinecone.create_index(
    name = "test",
    dimension = 1536, # Replace with your model dimensions
    metric = "cosine", # Replace with your model metric
    spec = ServerlessSpec(
        cloud="aws",
        region="us-west-2"
    ) 
)

#help(kb.create_canopy_index)

# read

#https://docs.pinecone.io/docs/get-record-ids

def get_db_content(question):

    result = context_engine.query([Query(text = question, top_k = 5)], max_context_tokens = 512)
    query = result.dict()["content"][0]['query']
    snippets = "\n\n".join(["source: {}\n\ntext: {}".format(x["source"], x["text"]) for x in result.dict()["content"][0]['snippets']])
    sources = "Sources:\n\n" + "\n\n".join([x["source"] for x in result.dict()["content"][0]['snippets']])
    
    return((query, snippets, sources))
    
Tokenizer.initialize()
kb = KnowledgeBase(index_name = environ["INDEX_NAME"])
kb.connect()
context_engine = ContextEngine(kb)

prompt = "how do i deploy a web server?"
query, snippets = get_db_content(prompt)
full_response = get_prompt_output(query, snippets)

print(full_response)

# update

def create_id(source):

  payload = base64.b64encode(x.encode("ascii")).decode("ascii")
  
  return(payload)

Tokenizer.initialize()
tokenizer = Tokenizer()

INDEX_NAME = "canopy--test"
kb = KnowledgeBase(index_name = INDEX_NAME)
kb.connect()

df = (
    pd
    .read_csv("modal_docs.csv")
    .assign(id_ = lambda df: [base64.b64encode(x.encode("ascii")).decode("ascii") for x in df.url.values])
    .rename(columns = {"url": "source"})
)

data = df.to_dict(orient = "records")

docs = [
    Document(id = x["id_"], text = x["text"], source = x["source"], metadata = {"title": x["metadata/title"]})
    for x in data
]

batch_size = 10

for i in range(0, len(docs), batch_size):
    kb.upsert(docs[i: i+batch_size])

# delete

pc = Pinecone(api_key = environ['PINECONE_API_KEY'])
index = pc.Index(CANOPY_INDEX_NAME)

index.delete(filter = {'date_published': {"$eq": 'Unavailable'}})
index.delete(delete_all = True)
index.delete(ids=["id-1", "id-2"], namespace='example-namespace')

# config

ACTOR_ID = "QbKEOrw6PkLcy4Xms"
APIFY_KEY = environ["APIFY_API"]
batch_size = 10
INDEX_NAME = 'hk-securities-laws-regulations'
CANOPY_INDEX_NAME = 'canopy--' + INDEX_NAME
client = ApifyClient(environ["APIFY_API"])
Tokenizer.initialize()
tokenizer = Tokenizer()
kb = KnowledgeBase(index_name = CANOPY_INDEX_NAME)
kb.connect()

def get_prompt_output(query, snippets):

    prompt_text = '''
    The user is asking:
    
    {}
    
    The text below is the knowledge you need to answer the user's question. Only use information from what is given below.
    If the question is not related to the sources, reply "I'm sorry I don't have the information to answer that question.":
    
    {}
    '''
   
    system_prompt = '''
    Hold
    '''

    messages = [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt_text.format(query, snippets)}]
    
    response = openai.chat.completions.create(
        model = "gpt-4-0125-preview",
        messages = messages, 
        max_tokens = 1000, 
        temperature = 0
    )
    
    prompt_output = response.choices[0].message.content
    
    return(prompt_output)

def get_db_content_kb(question):

    result = kb.query([Query(text = question, top_k = 5)])
    documents = result[0].documents
    
    return(documents)

def get_text_from_url(url):
    # Step 1: Send a GET request to the URL
    response = requests.get(url)
    
    # Step 2: Check if the request was successful
    if response.status_code == 200:
        # Step 3: Parse the HTML content
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Step 4: Extract the text from the HTML
        # This example extracts all text within the <body> tag
        text = soup.body.get_text()
        
        return text
    else:
        print(f"Failed to fetch the webpage. Status code: {response.status_code}")
        return None

def get_text_from_pdf_file(pdf_path):

    try: 
        text = extract_text(pdf_path)
    except:
        text = ''
        
    return text
    
def create_id(source):

  payload = base64.b64encode(source.encode("ascii")).decode("ascii")
  
  return(payload)

def read_txt(x):

    with open(x,'r') as f: 
        p = f.read()
    return(p)

def get_pdf_text_url(pdf_url):

    from apify_client import ApifyClient
    from os import environ

    # Initialize the ApifyClient with your API token
    client = ApifyClient(APIFY_KEY)
    
    # Prepare the Actor input
    run_input = {
        "urls": [pdf_url],
        "performChunking": False,
        "chunkSize": 1000,
        "chunkOverlap": 0,
    }
    
    # Run the Actor and wait for it to finish
    run = client.actor(ACTOR_ID).call(run_input = run_input)

    try:
        text = [item['text'] for item in client.dataset(run["defaultDatasetId"]).iterate_items()][0]
        text_joined = '\n\n'.join(text)
    except:
        text_joined = ''
    
    return(text_joined)

def get_response(query):
    
    documents = get_db_content_kb(query)
    snippets = [x.text for x in documents]
    
    context_tuples = [
        (x.source, x.metadata['date_published'], x.metadata['date_extracted'])
        for x in documents
    ]
    
    context_tuples_sorted = sorted(context_tuples, key = lambda x: x[1])
    
    context_list = [
        'Source: {}\n\nDate Published: {}\n\nDate Extracted: {}'.format(x[0], x[1], x[2]) 
        for x in context_tuples_sorted
    ]
    
    context_str = '\n\n'.join(context_list)
    
    response = get_prompt_output(query, snippets) + '\n\n' + context_str
    
    return(response)

directory_path = "data/general/"

file_paths = [
    "{}/{}".format(directory_path, f)
    for f in os.listdir(directory_path)
    if os.path.isfile(os.path.join(directory_path, f))
    and ".pdf" in f
]

file_paths = file_paths
print(len(file_paths))

df = pd.read_csv('')
# df = pd.DataFrame(columns = ['id', 'pdf_path', 'text', 'title', 'date_published', 'date_extracted', 'kb_id'])

# df = (
#     df # text is already there
#     .assign(id = lambda df: [''.join(random.choices(string.ascii_uppercase + string.digits, k = 17)) for i in range(len(df))])
#     .assign(title = lambda df: [x for x in df["metadata/title"].values])
#     .assign(date_published = lambda df: ['' for x in df["metadata/title"].values])
#     .assign(date_extracted = lambda df: [x for x in df["crawl/loadedTime"].values])
#     .assign(kb_id = lambda df: ['' for x in df["metadata/title"].values])
#     .rename(columns = {'source': 'url'})
# )

# df = (
#     df
#     .assign(id = lambda df: [''.join(random.choices(string.ascii_uppercase + string.digits, k = 17)) for i in range(len(df))])
#     .assign(pdf_path = lambda df: [process.extract(x, file_paths, scorer = fuzz.WRatio, limit = 1)[0][0] for x in df['source'].values])
#     .assign(text = lambda df: [get_pdf_text_file(pdf_path) for pdf_path in df['pdf_path'].values])
#     .assign(title = lambda df: [pdf_path.split('/')[-1].split('.pdf')[0] for pdf_path in df['pdf_path'].values])
#    # .assign(date_published = lambda df: ['NA' for x in df["title"].values])
#     .assign(date_extracted = lambda df: ['2024-03-20' for x in df["id"].values])
#     .assign(kb_id = lambda df: ['rules_standards_general' for x in df["id"].values]) 
# )

df = (
    df
    .assign(id = lambda df: [''.join(random.choices(string.ascii_uppercase + string.digits, k = 17)) for i in range(len(df))])
    .assign(text = lambda df: [get_pdf_text_url(pdf_path) for pdf_path in df['source'].values])
    .assign(title = lambda df: [x for x in df["source"].values])
    .assign(date_published = lambda df: ['NA' for x in df["source"].values])
    .assign(date_extracted = lambda df: ['2024-03-22' for x in df["id"].values])
    .assign(kb_id = lambda df: ['' for x in df["id"].values]) 
    .fillna("NA")
)

data = df.to_dict(orient = "records")

docs = [
    Document(
        id = x["id"],
        text = x["text"], 
        source = x['source'],
        metadata = {
            "title": x["title"],
            'date_published': x['date_published'],
            'date_extracted': x['date_extracted'],
            'kb_id':  x['kb_id']
        }
    )
    for x in data
]

for i in range(0, len(docs), batch_size):
    kb.upsert(docs[i: i + batch_size])

query = "Where is Waldo?"
response = get_response(query)
directory_path = "/home/kb/"

file_paths = [
    "{}/{}".format(directory_path, f)
    for f in os.listdir(directory_path) 
    if os.path.isfile(os.path.join(directory_path, f))
]

modal_dfs = (
    pd.concat([pd.read_csv(x) for x in file_paths])
    [["metadata/description", "metadata/title", "text", "url"]]
).fillna("n/a")

for i,x in enumerate(modal_dfs.to_dict(orient = "records")):
  content = "\n\n".join([x['url'], x['metadata/title'], x["metadata/description"], x['text']])
  with open("{}.txt".format(i), "w") as f: f.write(content)
