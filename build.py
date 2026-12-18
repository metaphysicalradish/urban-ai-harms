import json
d=json.load(open('urban-ai-harms-taxonomy.json'))
e={'meta':{k:d['meta'][k] for k in ('title','version','harmCount')},'categories':d['categories'],'harms':d['harms'],
   'references':d['references'],'implicitRelationships':{'edges':d['implicitRelationships']['edges']}}
t=open('template.html').read()
open('index.html','w').write(t.replace('__TAXONOMY_DATA__',json.dumps(e,indent=1,ensure_ascii=False)))
print('built')
