import os, sys, json, uuid, threading, time
from pathlib import Path
from datetime import datetime
import webview

BASE=Path(getattr(sys,'_MEIPASS',Path(__file__).parent))
DATA=Path(os.environ.get('APPDATA',Path.home()/'.config'))/'SKnexilis'
(DATA/'Awizacje').mkdir(parents=True,exist_ok=True); (DATA/'Ochrona').mkdir(parents=True,exist_ok=True)
AWI=DATA/'Awizacje'/'awizacje.json'; OCH=DATA/'Ochrona'/'awizacje.json'; CFG=DATA/'Awizacje'/'gmail.json'
def read(p,default):
 try:return json.loads(p.read_text(encoding='utf-8'))
 except:return default
def write(p,obj):p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8');tmp.replace(p)
class Api:
 def save_awizacja(self,a):
  rows=read(AWI,[]);a['id']=str(uuid.uuid4());a['utworzono']=datetime.now().isoformat(timespec='seconds');a['status']='Oczekuje na wysłanie';rows.insert(0,a);write(AWI,rows)
  cfg=read(CFG,{})
  if cfg.get('email') and cfg.get('app_password') and cfg.get('recipients'):
   try:
    import smtplib
    from email.message import EmailMessage
    m=EmailMessage();m['Subject']=f"[SK-AWIZACJA] {a.get('firma','')} {a.get('data_od','')}";m['From']=cfg['email'];m['To']=cfg['recipients'].replace(';',',');m.set_content(json.dumps(a,ensure_ascii=False,indent=2))
    with smtplib.SMTP_SSL('smtp.gmail.com',465,timeout=20) as s:s.login(cfg['email'],cfg['app_password']);s.send_message(m)
    a['status']='Wysłana';rows[0]=a;write(AWI,rows)
   except Exception as e:return {'ok':False,'error':str(e),'saved':True}
  return {'ok':True,'id':a['id']}
 def list_awizacje(self):return read(AWI,[])
 def list_ochrona(self):return read(OCH,[])
 def set_gmail(self,email,password,recipients):write(CFG,{'email':email,'app_password':password,'recipients':recipients});return True
 def register_entry(self,reg):return self._status(reg,'Na zakładzie','wjazd')
 def register_exit(self,reg):return self._status(reg,'Poza zakładem','wyjazd')
 def _status(self,reg,status,key):
  rows=read(OCH,[]);a=next((x for x in rows if x.get('rejestracja','').upper()==reg.upper()),None)
  if not a:return {'ok':False,'error':'Nie znaleziono rejestracji'}
  a['status']=status;a[key]=datetime.now().strftime('%d.%m.%Y %H:%M:%S');write(OCH,rows);return {'ok':True}
 def fetch_gmail(self):
  cfg=read(CFG,{})
  if not cfg.get('email') or not cfg.get('app_password'):return {'ok':False,'error':'Skonfiguruj konto Gmail.'}
  import imaplib,email
  m=imaplib.IMAP4_SSL('imap.gmail.com',993,timeout=20);m.login(cfg['email'],cfg['app_password']);m.select('INBOX',readonly=True);_,ids=m.search(None,'(SUBJECT "[SK-AWIZACJA]")');added=0;rows=read(OCH,[]);known={x.get('id') for x in rows}
  for n in (ids[0].split() if ids and ids[0] else [])[-200:]:
   _,parts=m.fetch(n,'(RFC822)');msg=email.message_from_bytes(parts[0][1]);body=''
   for part in msg.walk() if msg.is_multipart() else [msg]:
    if part.get_content_type()=='text/plain':
     try:body=part.get_payload(decode=True).decode(part.get_content_charset() or 'utf-8','replace')
     except:pass
   try:a=json.loads(body)
   except:continue
   if a.get('id') not in known:rows.append(a);added+=1
  try:m.logout()
  except Exception:pass
  write(OCH,rows);return {'ok':True,'added':added}

def launch(mode):
 api=Api()
 page='ochrona.html' if mode=='ochrona' else 'awizacje.html'
 file=BASE/'ui'/page
 if not file.exists():
  file=BASE/page
 if not file.exists():
  raise FileNotFoundError(f'Nie znaleziono strony {page} w katalogu ui ani obok programu.')
 webview.create_window('SK nexilis - '+('OCHRONA' if mode=='ochrona' else 'AWIZACJE'),file.as_uri(),js_api=api,width=1536,height=1024,min_size=(1200,800),background_color='#f3f5f8');webview.start(debug=False)
if __name__=='__main__':
 mode=sys.argv[1] if len(sys.argv)>1 else 'awizacje';launch(mode)
