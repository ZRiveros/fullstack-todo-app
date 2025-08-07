import cherrypy
from pymongo import MongoClient
from bson.objectid import ObjectId
import json

client = MongoClient("mongodb://localhost:27017/")
db = client["todo_db"]
todos = db["todos"]


def cors():
    cherrypy.response.headers["Access-Control-Allow-Origin"] = "*"
    cherrypy.response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    cherrypy.response.headers["Access-Control-Allow-Headers"] = "Content-Type"


cherrypy.tools.cors = cherrypy.Tool('before_handler', cors)


@cherrypy.expose
@cherrypy.tools.json_out()
class TodoAPI(object):
    @cherrypy.tools.json_in()
    def POST(self):
        data = cherrypy.request.json
        result = todos.insert_one(data)
        data["_id"] = str(result.inserted_id)
        return data

    def GET(self, todo_id=None):
        if todo_id:
            todo = todos.find_one({"_id": ObjectId(todo_id)})
            if todo:
                todo["_id"] = str(todo["_id"])
                return todo
            cherrypy.response.status = 404
            return {"error": "Not found"}
        else:
            return [
                {**t, "_id": str(t["_id"])} for t in todos.find()
            ]

    @cherrypy.tools.json_in()
    def PUT(self, todo_id):
        data = cherrypy.request.json
        result = todos.update_one({"_id": ObjectId(todo_id)}, {"$set": data})
        if result.matched_count:
            return {"status": "updated"}
        cherrypy.response.status = 404
        return {"error": "Not found"}

    def DELETE(self, todo_id):
        result = todos.delete_one({"_id": ObjectId(todo_id)})
        if result.deleted_count:
            return {"status": "deleted"}
        cherrypy.response.status = 404
        return {"error": "Not found"}

    def OPTIONS(self, todo_id=None):
        cherrypy.response.headers["Access-Control-Allow-Origin"] = "*"
        cherrypy.response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        cherrypy.response.headers["Access-Control-Allow-Headers"] = "Content-Type"


if __name__ == '__main__':
    cherrypy.tree.mount(
        TodoAPI(), '/todos',
        {'/': {
            'request.dispatch': cherrypy.dispatch.MethodDispatcher(),
            'tools.cors.on': True
        }}
    )
    cherrypy.config.update(
        {'server.socket_host': '0.0.0.0', 'server.socket_port': 8080})
    cherrypy.engine.start()
    cherrypy.engine.block()

"""
app.py
------
CherryPy REST API for Todo app.
Handles CRUD operations and connects to MongoDB.
Last updated: 2025-08-07
"""
