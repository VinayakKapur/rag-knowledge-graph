import weaviate
import json
from uuid import UUID
from collections import defaultdict
from time import sleep
from tabulate import tabulate  # You might need to pip install tabulate



def connect_to_weaviate():
    client = weaviate.connect_to_local()
    print("I am connected top the locxal db WOW")
    return client

class WeaviateJSONEncoder(json.JSONEncoder):
    def default(self, obj):
        if hasattr(obj, '_weaviate_uuid'):
            return str(obj._weaviate_uuid)
        if isinstance(obj, UUID):
            return str(obj)
        return super().default(obj)

def analyze_vectors(obj):
    has_vector = hasattr(obj, 'vector') and obj.vector is not None
    return {
        "has_embedding": has_vector,
        "vector_dimension": len(obj.vector) if has_vector else None
    }

def parse_node_content(content_str):
    try:
        node_content = json.loads(content_str)
        return {
            "node_id": node_content.get("id_"),
            "relationships": node_content.get("relationships", {}),
            "metadata": node_content.get("metadata", {}),
            "text_info": {
                "start_char_idx": node_content.get("start_char_idx"),
                "end_char_idx": node_content.get("end_char_idx"),
                "text": node_content.get("text", "")
            }
        }
    except:
        return None

def object_to_dict(obj):
    if hasattr(obj, 'properties'):
        properties = obj.properties
        
        node_content = None
        if '_node_content' in properties:
            node_content = parse_node_content(properties['_node_content'])
        
        embedding_info = analyze_vectors(obj)
        
        return {
            'id': str(obj.uuid) if hasattr(obj, 'uuid') else None,
            'basic_info': {
                'file_name': properties.get('file_name'),
                'file_type': properties.get('file_type'),
                'file_size': properties.get('file_size'),
                'creation_date': properties.get('creation_date'),
                'last_modified_date': properties.get('last_modified_date'),
                'page_label': properties.get('page_label'),
                'node_type': properties.get('_node_type')
            },
            'document_refs': {
                'doc_id': properties.get('doc_id'),
                'document_id': properties.get('document_id'),
                'ref_doc_id': properties.get('ref_doc_id')
            },
            'content': {
                'text': properties.get('text'),
                'parsed_node_content': node_content
            },
            'derived_data': {
                'has_relationships': bool(node_content and node_content.get('relationships')),
                'relationship_count': len(node_content.get('relationships', {})) if node_content else 0,
                'text_length': len(properties.get('text', '')),
                'embedding_analysis': embedding_info
            }
        }
    return obj

def get_collection_model(client, collection_name):
    try:
        all_collections = client.collections.list_all()
        # print(all_collections)
        collection = client.collections.get(collection_name)
        config = collection.config.get()
        properties = config.properties
        vectorizer_config = config.vectorizer_config

        # print("Properties:", properties)
        # print("Vectorizer Config:", vectorizer_config)
        # collection = client.collections.get()
        # # properties = collection.config.get()
        # properties = collection.properties
        # vectorizer = collection.vectorizer
        # # properties = collection.properties.get()

        return {
            "name": collection_name,
            "properties": properties,
            "vector_config": vectorizer_config
        }
    except Exception as e:
        print(f"Error fetching collection model: {e}")
        return None

def get_all_objects(client, collection_name, limit=1000):
    try:
        collection = client.collections.get(collection_name)
        query_response = collection.query.fetch_objects(
            limit=limit,
            include_vector=True
        )
        return query_response.objects
    except Exception as e:
        print(f"Error fetching objects: {e}")
        return None

def generate_summary(database_content):
    summary = {
        "total_collections": len(database_content),
        "collections": {},
        "total_objects": 0,
        "embedding_statistics": defaultdict(int),
        "file_types": defaultdict(int),
        "relationships": {
            "total_relationships": 0,
            "objects_with_relationships": 0
        }
    }

    for collection_name, collection_data in database_content.items():
        collection_summary = {
            "object_count": 0,
            "with_embeddings": 0,
            "with_relationships": 0,
            "total_relationships": 0,
            "unique_files": set(),
            "text_stats": {
                "total_chars": 0,
                "avg_chars": 0
            }
        }
        
        objects = collection_data.get("objects", [])
        for obj in objects:
            collection_summary["object_count"] += 1
            
            # Count embeddings
            if obj["derived_data"]["embedding_analysis"]["has_embedding"]:
                collection_summary["with_embeddings"] += 1
            
            # Count relationships
            if obj["derived_data"]["has_relationships"]:
                collection_summary["with_relationships"] += 1
                collection_summary["total_relationships"] += obj["derived_data"]["relationship_count"]
            
            # Track unique files
            if "file_name" in obj["basic_info"]:
                collection_summary["unique_files"].add(obj["basic_info"]["file_name"])
            
            # Text statistics
            collection_summary["text_stats"]["total_chars"] += obj["derived_data"]["text_length"]
            
            # File types
            if "file_type" in obj["basic_info"]:
                summary["file_types"][obj["basic_info"]["file_type"]] += 1
        
        # Calculate averages
        if collection_summary["object_count"] > 0:
            collection_summary["text_stats"]["avg_chars"] = (
                collection_summary["text_stats"]["total_chars"] / 
                collection_summary["object_count"]
            )
        
        # Convert set to list for JSON serialization
        collection_summary["unique_files"] = list(collection_summary["unique_files"])
        
        summary["collections"][collection_name] = collection_summary
        summary["total_objects"] += collection_summary["object_count"]
        summary["relationships"]["total_relationships"] += collection_summary["total_relationships"]
        summary["relationships"]["objects_with_relationships"] += collection_summary["with_relationships"]
        summary["embedding_statistics"]["total_with_embeddings"] += collection_summary["with_embeddings"]
    
    return summary

def verify_database_empty():
    client = weaviate.connect_to_local()
    print("got here")
    print("---------")
    print("---------")
    print("---------")

    collections = client.collections.list_all(simple=False)
    
    
    if not collections:
        print("Database is empty - no collections found")
        print("---------")
        print("---------")
        print("---------")


        return True
        
    print(f"Found {len(collections)} collections: {collections}")
    print("Database is empty - no collections found")
    print("---------")
    print("---------")
    print("---------")
    return False

def delete_all_data():
    print("hel;lo I goit there")
    client = weaviate.connect_to_local()
    client.collections.delete_all()
    # collection_name = "LlamaIndex"
    # client.collections.delete(collection_name)

def main():
    # confirm = input("Are you sure you want to delete ALL data from the database? (yes/no): ")
    # if confirm.lower() == 'yes':
    #         delete_all_data()
    #         verify_database_empty()
    # else:
    #         print("Deletion cancelled.")
    try:
        client = weaviate.connect_to_local()
        collections = client.collections.list_all()
        
        database_content = {}
        collection_models = {}

        for collection_name in collections:
            collection_models[collection_name] = get_collection_model(client, collection_name)
            objects = get_all_objects(client, collection_name)
            if objects:
                database_content[collection_name] = {
                    "objects": [object_to_dict(obj) for obj in objects]
                }
    # #  
         

        for collection_name in collection_models:
            # collection_name = "LLama Index"
            collection = client.collections.get(collection_name)
            config = collection.config.get()
            properties = config.properties
            vectorizer_config = config.vectorizer_config

        

            print(f"Collection: {collection_name}")
            print("=" * 50)
            print("\nProperties:")
            print("-" * 50)
            print(f"{'Name':<20} {'Type':<10} Description")
            print("-" * 80)
            
            for prop in config.properties:
                print(f"{prop.name:<20} {str(prop.data_type):<10} {prop.description}")
            
            print("\n")
        # summary = generate_summary(database_content)
        # print_database_content()
        # final_output = { 

        #      "data": database_content,
        #     #  "collection_models": collection_models,
        #     #"summary": summary
        # }
        
        
    finally:
        client.close()
        # print(final_output)

        
        # print(json.dumps(
        #     final_output, 
        #     indent=2, 
        #     sort_keys=True, 
        #     cls=WeaviateJSONEncoder
        # ))
    # finally:
    #     # print("Available methods:", dir(client))
    #     client.close()




def print_database_content():
    try:
        client = weaviate.connect_to_local()
        collections = client.collections.list_all()
        
        for collection_name in collections:
            print(f"\n=== Collection: {collection_name} ===\n")
            
            # Get objects from collection
            collection = client.collections.get(collection_name)
            objects = collection.query.fetch_objects(limit=10).objects
            
            if objects:
                # Extract data for table
                table_data = []
                headers = ['ID', 'File Name', 'Text (preview)', '_node_content', 'Creation Date']
                # headers = ['ID', 'File Name', 'Text (preview)', 'File Type', 'Creation Date']

                for obj in objects:
                    row = [
                        str(obj.uuid)[:8] + '...',  # Truncated ID
                        obj.properties.get('file_name', 'N/A'),
                        obj.properties.get('text', 'N/A')[:10] + '...' if obj.properties.get('text') else 'N/A',
                        obj.properties.get('_node_content', 'N/A')[:100] + '...' if obj.properties.get('_node_content') else 'N/A',
                        obj.properties.get('creation_date', 'N/A')
                    ]
                    table_data.append(row)
                for obj in objects:
                    row = [
                        
                        obj.properties.get('_node_content', 'N/A') + '...' if obj.properties.get('_node_content') else 'N/A',
                        
                    ]
                    table_data.append(row)
                obj.properties.get('_node_content', 'N/A')[:100] + '...' if obj.properties.get('_node_content') else 'N/A'
                # Print table
                print(tabulate(table_data, headers=headers, tablefmt='grid'))
                print(f"\nTotal objects: {len(objects)}")
            else:
                print("No objects found in collection")
            
    finally:
        client.close()


if __name__ == "__main__":
    main()