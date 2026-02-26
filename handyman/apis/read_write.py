
def read_db_via_tunnel(qry):

  cmd = [
    "ssh", 
    "-i",
    "C:", 
    "-N",
    "-L", 
    "localhost",
    "ec2"    
  ]

  p = Popen(cmd, stdout=PIPE, shell=False)
  con_str = "postgresql+psycopg2://UN:PW@localhost:5432/DB"
  eng = create_engine(con_str)
  df = pd.read_sql(qry, eng)
  p.kill()
  
  return df
