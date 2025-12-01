import pymongo
from flask import Flask
from elasticsearch2 import Elasticsearch
mongo = pymongo.MongoClient("localhost", 27017)
app = Flask(__name__)
es=Elasticsearch()
