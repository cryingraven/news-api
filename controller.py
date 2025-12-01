from app import app,es
from flask import Response,request
import jsons as json
@app.route('/home/<page>', methods=['GET'])
def home(page):
    start=10*int(page)
    data=es.search('news-index',body={
        "sort":{
            "publish_date": "desc"
        },
        "from": start,
        "query": {
            "exists": {
                "field": "publish_date"
            }
        }
    })
    articles=[article['_source'] for article in data['hits']['hits']]
    return Response(json.dumps(articles),mimetype='application/json')
@app.route('/youtube/<page>', methods=['GET'])
def youtube(page):
    start=10*int(page)
    data=es.search('ytnews-index',body={
        "sort":{
            "publish_date": "desc"
        },
        "from": start,
        "query": {
            "exists": {
                "field": "publish_date"
            }
        }
    })
    articles=[article['_source'] for article in data['hits']['hits']]
    return Response(json.dumps(articles),mimetype='application/json')
@app.route('/trend/<page>', methods=['GET'])
def trend(page):
    start=10*int(page)
    data=es.search('news-index',body= {
        "sort":{
            "publish_date": "desc"
        },
        "from": start,
        "query": {
            "range" : {
                "publish_date" : {
                    "gte" : "now-7d/d",
                    "lt" :  "now/d"
                }
            }
        },
        "aggs": {
            "wordcloud": {
                "significant_terms": {
                    "field": "keyword",
                    "size": 0,
                }
            }
        }
    })
    articles=[article['_source'] for article in data['hits']['hits']]
    return Response(json.dumps(articles),mimetype='application/json')
@app.route('/tag/<tag>/<page>', methods=['GET'])
def tag(tag,page):
    start=10*int(page)
    data=es.search('news-index',body= {
        "sort":{
            "publish_date": "desc"
        },
        "from": start,
        "query": {
            "terms" : {
                "keyword" : [tag]
            }
        }
    })
    articles=[article['_source'] for article in data['hits']['hits']]
    return Response(json.dumps(articles),mimetype='application/json')
@app.route('/tags', methods=['GET'])
def tags():
    data=es.search('news-index',body= {
        "size": 0,
        "query": {
            "range" : {
                "publish_date" : {
                    "gte" : "now-7d/d",
                    "lt" :  "now/d"
                }
            }
        },
        "aggs": {
            "wordcloud": {
                "significant_terms": {
                    "field": "keyword",
                    "size": 60,
                }
            }
        }
    })
    tags=[bucket for bucket in data['aggregations']['wordcloud']['buckets']]
    return Response(json.dumps(tags),mimetype='application/json')
@app.route('/search', methods=['GET'])
def search():
    query=request.args.get('query')
    page=request.args.get('page')
    if page is None:
        page=0
    start=10*int(page)
    data=es.search('news-index',body={
        "from": start,
        "query": {
            "query_string":{
                "query": query
            }
        }
    })
    articles=[article['_source'] for article in data['hits']['hits']]
    return Response(json.dumps(articles),mimetype='application/json')