from apify_client import ApifyClient
from os import environ

def get_pdf_text(pdf_url):

    # Initialize the ApifyClient with your API token
    client = ApifyClient(environ["APIFY_API"])
    
    # Prepare the Actor input
    run_input = {
        "pdfUrl": df.url.values[0],
        "savePdfFile": False,
        "proxyConfiguration": { "useApifyProxy": True },
    }
    
    run = client.actor("nFeaCNWEkbpcXxCRd").call(run_input = run_input)
    text = [item['text'] for item in client.dataset(run["defaultDatasetId"]).iterate_items()][0]
    text_joined = '\n\n'.join(text)
    
    return text_joined