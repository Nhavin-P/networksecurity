from pymongo.mongo_client import MongoClient

uri = "mongodb+srv://udhayakishore85_db_user:y6zNplu9AZurKebH@cluster0.9u7iys0.mongodb.net/?retryWrites=true&w=majority"

# Create a new client and connect to the server
client = MongoClient(uri)

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)


