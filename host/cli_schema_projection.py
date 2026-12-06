"""CLI shape representation; original full Schema/validation remain unchanged.

Unsupported cross-field conditions/uniqueness remain in the original prompt
and original validator. Singleton oneOf is flattened without changing meaning.
"""
from copy import deepcopy

def for_cli(schema):
    result=deepcopy(schema);removed=[]
    def visit(node,path):
        if not isinstance(node,dict):return
        if 'oneOf' in node:
            variants=node['oneOf']
            annotations={k:v for k,v in node.items() if k!='oneOf'}
            if len(variants)!=1 or set(annotations)-{'$schema','title','description','$comment'}:
                raise ValueError('Unsupported non-singleton oneOf at '+repr(path))
            old=deepcopy(node);inner=deepcopy(variants[0])
            for key,value in annotations.items():
                if key in inner and inner[key]!=value:raise ValueError('Conflicting Schema annotation at '+repr(path))
                inner[key]=value
            removed.append({'kind':'replace_node','path':path,'value':old})
            node.clear();node.update(inner)
        if 'allOf' in node:
            clauses=node['allOf']
            if not all(isinstance(c,dict) and set(c)<= {'if','then','else'} for c in clauses):
                raise ValueError('Unsupported structural allOf at '+repr(path))
            removed.append({'kind':'remove_keyword','path':path+['allOf'],'value':node.pop('allOf')})
        if 'uniqueItems' in node:
            removed.append({'kind':'remove_keyword','path':path+['uniqueItems'],'value':node.pop('uniqueItems')})
        for keyword in ['properties','$defs','definitions','patternProperties','dependentSchemas']:
            for name,child in node.get(keyword,{}).items():visit(child,path+[keyword,name])
        for keyword in ['items','contains','additionalProperties','propertyNames','not','if','then','else',
                        'unevaluatedProperties','unevaluatedItems']:
            child=node.get(keyword)
            if isinstance(child,dict):visit(child,path+[keyword])
        for keyword in ['anyOf','oneOf','allOf','prefixItems']:
            for i,child in enumerate(node.get(keyword,[])):visit(child,path+[keyword,i])
    visit(result,[])
    return result,removed

def restore(projected,removed):
    result=deepcopy(projected)
    for entry in reversed(removed):
        kind=entry.get('kind','remove_keyword')
        if kind=='replace_node' and not entry['path']:
            result=deepcopy(entry['value']);continue
        node=result
        for part in entry['path'][:-1]:node=node[part]
        if kind=='remove_inferred_type':node.pop(entry['path'][-1])
        else:node[entry['path'][-1]]=deepcopy(entry['value'])
    return result
