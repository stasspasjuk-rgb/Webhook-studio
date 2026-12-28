from flask import Flask,request,jsonify,render_template
import requests,re,threading,webbrowser
from werkzeug.serving import make_server
app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=25*1024*1024
@app.get('/')
def index(): return render_template('index.html')
def hook(s):
 if not re.fullmatch(r'https://(?:discord\.com|discordapp\.com)/api/(?:v\d+/)?webhooks/\d+/[\w-]+/?',s): raise ValueError('Некорректная ссылка вебхука Discord')
 return s.rstrip('/')
def result(r):
 try: data=r.json()
 except ValueError: data={'message':r.text}
 return jsonify(data),r.status_code
@app.post('/info')
def info():
 try:
  r=requests.get(hook(request.json.get('url','')),timeout=15,allow_redirects=False)
  if not r.ok:return result(r)
  d=r.json();return jsonify(name=d.get('name'),avatar=f"https://cdn.discordapp.com/avatars/{d['id']}/{d['avatar']}.png" if d.get('avatar') else '')
 except ValueError as e:return jsonify(message=str(e)),400
 except requests.RequestException:return jsonify(message='Не удалось подключиться к Discord'),502
@app.post('/send')
def send():
 import json
 try:
  d=json.loads(request.form['payload']);url=hook(d.pop('url'));d['allowed_mentions']={'parse':[]}
  files={};
  for i,f in enumerate(request.files.getlist('images')):
   files[f'files[{i}]']=(f.filename,f.stream,f.mimetype)
  r=requests.post(url,params={'wait':'true','with_components':'true'},data={'payload_json':json.dumps(d)} if files else None,files=files or None,json=None if files else d,timeout=30,allow_redirects=False)
  return result(r)
 except (ValueError,KeyError) as e:return jsonify(message=str(e)),400
 except requests.RequestException:return jsonify(message='Ошибка подключения к Discord'),502
if __name__=='__main__':
 server=make_server('127.0.0.1', 0, app);url=f'http://127.0.0.1:{server.server_port}';print('Webhook Studio: '+url,flush=True);threading.Timer(.6,lambda:webbrowser.open(url)).start();server.serve_forever()
