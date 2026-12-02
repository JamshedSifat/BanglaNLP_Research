from pathlib import Path
import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from inference import load_model,predict
from overview import render_overview, render_footer
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'
st.set_page_config(page_title='Bangla NLP Lab',page_icon='🧠',layout='wide',initial_sidebar_state='collapsed')
st.html('''<style>
:root{--ink:#10273d;--accent:#087e82} .stApp{background:#f5f8fc;color:#10273d} .block-container{max-width:1280px;padding:2rem 3rem 3rem} [data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"],[data-testid="collapsedControl"]{display:none!important} [data-testid="stHeader"]{background:transparent} [data-testid="stToolbar"]{display:none} html{scroll-behavior:smooth} [id]{scroll-margin-top:28px} .site-brand{display:flex;align-items:center;justify-content:space-between;margin:0 0 12px;gap:12px}.brand-name{font-size:25px;font-weight:800;letter-spacing:-1px;color:#10273d}.brand-name span{color:#087e82}.brand-meta{font-size:12px;color:#52677c;font-weight:600;letter-spacing:1px} .site-nav{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:12px 0 22px}.site-nav a,.jump-link{color:#12384d!important;text-decoration:none!important;background:white;border:1px solid #dce6ef;border-radius:10px;padding:10px 16px;font-size:14px;font-weight:650;transition:background .15s}.site-nav a:hover,.jump-link:hover{background:#d7f2ee}.site-nav a.primary,.jump-link.primary{background:#087e82;color:white!important;border-color:#087e82}.section-head{margin:36px 0 18px;padding:24px 28px;background:linear-gradient(120deg,#10273d,#184b5e);border-radius:18px;color:white}.section-head small{color:#85ded5;letter-spacing:2px;font-size:11px;font-weight:700}.section-head h2{color:white!important;margin:5px 0;font-size:1.8rem;padding:0}.section-head p{color:#d6e7ee;margin:0}.toplink{text-align:right;margin:15px 0}.toplink a{color:#087e82;font-weight:650;text-decoration:none}.stApp [data-testid="stMetric"]{background:white;border:1px solid #dce6ef;border-radius:16px;padding:18px;box-shadow:0 5px 18px #10273d08;color:#10273d}.stApp [data-testid="stMetricValue"]{color:#087e82;font-weight:750}.stApp [data-testid="stMetricLabel"]{color:#42586c}.stApp [data-testid="stButton"] button[kind="primary"]{background:#087e82;border-color:#087e82;color:white;border-radius:10px}.stApp [data-testid="stButton"] button{border-radius:10px}.checkpoint-strip{font-size:13px;color:#42586c;padding:12px 15px;background:#fff;border:1px solid #dce6ef;border-radius:12px;margin-bottom:16px} @media(max-width:760px){.block-container{padding:1.2rem}.site-brand{align-items:flex-start;flex-direction:column}.site-nav a{padding:8px 10px}.section-head{padding:18px}}
</style>''')
summary=json.loads((DATA/'research_summary.json').read_text()); final=json.loads((DATA/'final_test_results.json').read_text())
@st.cache_resource(show_spinner=False)
def cached_model(kind): return load_model(kind)
def pct(x): return f'{x:.2%}'
def read(n): return pd.read_csv(DATA/(n+'.csv'))
def graph(df,x,y,title,metrics):
    frame=df.melt(id_vars=[x],value_vars=metrics,var_name='Metric',value_name='Score').dropna()
    fig=px.bar(frame,x='Score',y=x,color='Metric',barmode='group',orientation='h',title=title,color_discrete_sequence=['#176B70','#6885A3','#E5A34B','#A18AA7'])
    fig.update_layout(height=max(300,len(df)*55+130),margin=dict(l=10,r=20,t=55,b=20),legend_orientation='h',yaxis_title=None,xaxis_title=None)
    fig.update_layout(template='plotly_white',paper_bgcolor='#ffffff',plot_bgcolor='#ffffff',font=dict(color='#10273d')); fig.update_xaxes(range=[0,1],tickformat='.0%'); fig.update_yaxes(autorange='reversed'); st.plotly_chart(fig,use_container_width=True)
def status(kind): return all((ROOT/'models'/kind/f).is_file() for f in ('config.json','model.safetensors','tokenizer.json'))

def section(anchor, number, title, description):
    st.html(f'<div id="{anchor}" class="section-head"><small>{number} / RESEARCH DEMONSTRATION</small><h2>{title}</h2><p>{description}</p></div>')

def back_to_top():
    st.html('<div class="toplink"><a href="#home">↑ Back to top</a></div>')

st.html('<div id="home" class="site-brand"><div class="brand-name">Bangla<span>NLP</span> Lab</div><div class="brand-meta">UAP / CSE 414 / GROUP 02</div></div>')
st.html('<nav class="site-nav" aria-label="Main navigation"><a href="#home">Overview</a><a href="#team">Research team</a><a class="primary" href="#live-demo">Live prediction</a><a href="#results">Model performance</a><a href="#analysis">Research analysis</a></nav>')
render_overview(summary, final)
section('live-demo','01','Live prediction','Interact with the original trained BanglaBERT checkpoints.')
st.html('<div class="checkpoint-strip">'+ ' &nbsp; · &nbsp; '.join(('✓ ' if status(k) else '⚠ ')+k.title()+(' files present' if status(k) else ' files missing') for k in ('sentiment','emotion'))+' &nbsp; · &nbsp; No retraining required</div>')
st.subheader('Analyze Bengali text'); st.caption('Predictions are computed from local model weights, never simulated.')
example=st.selectbox('Example input',['Custom text','আজ আমার অনেক ভালো লাগছে।','আমি খুব চিন্তিত এবং ভয় পাচ্ছি।','আজ আকাশ মেঘলা।','এমন আচরণে আমি খুব রেগে গেছি।'])
text=st.text_area('Bangla text',value='' if example=='Custom text' else example,height=130,key='input_'+example)
mode=st.radio('Models',['Both','Sentiment','Emotion'],horizontal=True)
with st.expander('Inference settings'):
    norm=st.checkbox('Apply BanglaBERT normalizer',value=True,help='Training preprocessing code was not available; verify this setting against the original training pipeline.')
    length=st.selectbox('Sentiment maximum tokens',[128,256,512],index=0,help='128 is a demo default; confirm against sentiment training code. Emotion uses saved max_length=128.')
if st.button('Analyze text',type='primary',use_container_width=True):
    if not text.strip(): st.warning('Please enter a sentence.')
    else:
        results={}; errors={}
        for kind in ['sentiment','emotion'] if mode=='Both' else [mode.lower()]:
            try:
                with st.spinner('Running '+kind+' model…'):
                    results[kind]=predict(cached_model(kind),kind,text,norm,length if kind=='sentiment' else 128)
            except Exception as e: errors[kind]=str(e)
        st.session_state['result']={'input':text,'mode':mode,'norm':norm,'length':length,'results':results,'errors':errors}
r=st.session_state.get('result')
if r and (r['input'],r['mode'],r['norm'],r['length'])==(text,mode,norm,length):
    for k,e in r['errors'].items(): st.error(f'{k.title()}: {e}')
    for k,result in r['results'].items():
        st.subheader(k.title()); st.success('Detected: '+(', '.join(result['selected']) or 'No emotion exceeded its threshold'))
        labels=list(result['scores']); scores=list(result['scores'].values()); fig=go.Figure(go.Bar(x=labels,y=scores,marker_color=['#176B70' if l in result['selected'] else '#A7B8C6' for l in labels],name='Model score'))
        if k=='emotion': fig.add_scatter(x=labels,y=[result['thresholds'][l] for l in labels],mode='markers',marker=dict(symbol='diamond',size=11,color='#D68732'),name='Decision threshold')
        fig.update_layout(template='plotly_white',paper_bgcolor='#ffffff',plot_bgcolor='#ffffff',font=dict(color='#10273d')); fig.update_yaxes(range=[0,1],tickformat='.0%'); fig.update_layout(height=330,margin=dict(t=10,b=10),legend_orientation='h'); st.plotly_chart(fig,use_container_width=True)
        st.caption('Scores are model outputs, not guaranteed calibrated probabilities. Emotion scores are independent and need not sum to 100%.')
    if r['results']: st.download_button('Export prediction JSON',json.dumps(r,ensure_ascii=False,indent=2),'prediction.json','application/json')
back_to_top()
section("results","02","Model performance","Recorded benchmark results and evaluation metrics.")
t1,t2=st.tabs(['Sentiment · SentNoB','Emotion · EmoNoBa'])
with t1:
    df=read('sentiment'); graph(df,'Model','Macro F1','Sentiment benchmark',['Accuracy','Macro F1']); st.dataframe(df,hide_index=True,use_container_width=True,column_config={c:st.column_config.NumberColumn(format='percent') for c in df.columns[1:]}); st.download_button('Download sentiment CSV',df.to_csv(index=False),'sentiment.csv')
with t2:
    a,b,c,d=st.columns(4); a.metric('Final micro F1',pct(final['micro_f1'])); b.metric('Final macro F1',pct(final['macro_f1'])); c.metric('Exact match',pct(final['exact_match_accuracy'])); d.metric('Hamming loss ↓',pct(final['hamming_loss']))
    df=read('emotion'); graph(df,'Model','Macro F1','Emotion benchmark',['Micro F1','Macro F1']); st.dataframe(df,hide_index=True,use_container_width=True,column_config={c:st.column_config.NumberColumn(format='percent') for c in df.columns[1:]}); st.warning('Corrected dataset results are not necessarily directly comparable with earlier runs.'); st.download_button('Download emotion CSV',df.to_csv(index=False),'emotion.csv')
    th=read('threshold'); graph(th,'Emotion','Validation_F1','Per-emotion validation F1',['Validation_F1']); st.dataframe(th,hide_index=True,use_container_width=True)
back_to_top()
section("analysis","03","Research analysis","Subgroup, domain and topic-level evaluation.")
st.caption('Saved subgroup/domain/topic reports from FINAL_RESEARCH_RESULTS; checkpoint provenance is not confirmed for these tables.')
a,b=st.columns(2); a.metric('Non-admin micro F1','76.97%'); b.metric('Admin micro F1','51.63%',delta='−25.34 pp',delta_color='inverse')
for name,col,title in [('admin','Group','Admin subgroup'),('domain','Domain','Social media domains'),('topic','Topic','Topic-level performance')]:
    df=read(name); graph(df,col,'Macro F1',title,['Micro F1','Macro F1']); st.dataframe(df,hide_index=True,use_container_width=True); st.download_button('Download '+name+' CSV',df.to_csv(index=False),name+'.csv')
st.warning('Small sample sizes (Health: 5, Fashion: 8, Twitter: 42) limit conclusions.')
st.subheader('Documented limitations');
for item in summary['limitations']: st.write('• '+item)

back_to_top()
render_footer()
st.divider(); st.caption('Source: Bangla_NLP_Final_Research / FINAL_RESEARCH_RESULTS and BanglaBERT_FINAL · Saved experimental results, not newly evaluated scores.')
