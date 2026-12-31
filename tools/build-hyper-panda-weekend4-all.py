#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يجمع الدفعتين (ص٢–ص٨ + ص٩–ص٢٠) ويكتبهم مرة واحدة."""
import json,os,importlib.util
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(f,n):
    spec=importlib.util.spec_from_file_location(n,os.path.join(HERE,f)); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
m1=load('tools/build-hyper-panda-weekend4.py','m1'); m2=load('tools/build-hyper-panda-weekend4-b.py','m2')
rows1=m1.build()
for r in rows1:
    r['srcBox']=list(m2.BOX1[r['pageNo']][int(r['id'].rsplit('-c',1)[1])-1])
rows=rows1+m2.build()
p=os.path.join(HERE,'offers.json'); data=json.load(open(p,encoding='utf-8'))
data=[o for o in data if not str(o.get('id','')).startswith('hp-wk4-')]+rows
open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
print('rows',len(rows),'total',len(data))
