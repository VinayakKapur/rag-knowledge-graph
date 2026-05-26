import weaviate
from typing import Optional, Dict, List
import json

class WeaviateExplorer:
    def __init__(self, url: str, api_key: Optional[str] = None):
        """Initialize Weaviate client with the given URL and optional API key."""
        auth_config = weaviate.AuthApiKey(api_key) if api_key else None
        self.client = weaviate.connect_to_local()
        # weaviate.WeaviateClient(
        #     connection_params=weaviate.ConnectionParams(url=url),
        #     auth_client_secret=auth_config
        # )

    def describe_schema(self, pretty: bool = True) -> str:
        """
        Get the complete schema of the database in JSON format.

        Args:
            pretty (bool): Whether to format the JSON output with indentation

        Returns:
            str: JSON string describing the schema
        """
        schema = self.client.collections.list_all()
        schema_dict = {}
        for collection_name in schema:
            collection = self.client.collections.get(collection_name)
            collection_config = collection.config.get()
            schema_dict[collection_name] = {
                'properties': [
                    {
                        'name': prop.name,
                        'data_type': prop.data_type,
                        'description': prop.description,
                        # 'index_inverted': prop.index_inverted
                    }
                    for prop in collection_config.properties
                ]
            }

        if pretty:
            return json.dumps(schema_dict, indent=2)
        return json.dumps(schema_dict)

    def dump_collection(self,
                        collection_name: str,
                        limit: int = 100,
                        properties: Optional[List[str]] = None) -> List[Dict]:
        """
        Dump data from a specific collection with a limit.

        Args:
            collection_name (str): Name of the collection to query
            limit (int): Maximum number of objects to retrieve
            properties (List[str]): Specific properties to retrieve. If None, gets all properties.

        Returns:
            List[Dict]: List of objects from the collection
        """
        try:
            # Get the collection
            collection = self.client.collections.get(collection_name)

            # Build and execute query
            query = collection.query.fetch_objects(
                limit=limit,
                include_vector=False
            )

            if properties:
                query = query.with_fields(properties)

            # Execute query
            result = query.do()

            # Convert objects to dictionaries
            return [obj.to_dict() for obj in result.objects]

        except Exception as e:
            print(f"Error querying collection {collection_name}: {str(e)}")
            return []

    def get_collection_info(self, collection_name: str) -> Dict:
        """
        Get detailed information about a specific collection.

        Args:
            collection_name (str): Name of the collection

        Returns:
            Dict: Collection information including property types and descriptions
        """
        try:
            collection = self.client.collections.get(collection_name)
            collection_config = collection.config.get()
            print("++++++++")
            print(collection_config)
            print("++++++++")

            collection_info = {
                'properties': [
                    {
                        'name': prop.name,
                        'data_type': prop.data_type,
                        'description': prop.description,
                        # 'index_inverted': prop.index_inverted
                    }
                    for prop in collection_config.properties
                ]
            }
            return collection_info
        except Exception as e:
            print(f"Error getting collection info: {str(e)}")
            return {}

    def list_collections(self) -> List[str]:
        """
        Get a list of all collection names in the database.

        Returns:
            List[str]: List of collection names
        """
        try:
            collections = self.client.collections.list_all()
            return collections  # Since it's already a list of collection names
        except Exception as e:
            print(f"Error listing collections: {str(e)}")
            return []

# Example usage
def main():
    # Initialize the explorer
    explorer = WeaviateExplorer(
        url="http://localhost:8080",  # Replace with your Weaviate URL
        api_key=None  # Add your API key if required
    )

    # List all collections
    print("\nAvailable collections:")
    collections = explorer.list_collections()
    for collection in collections:
        print(f"- {collection}")

    # Get and print schema
    print("\nDatabase Schema:")
    print(explorer.describe_schema())

    # Example: Dump data from a specific collection
    if collections:
        collection_name = "LlamaIndex"
        print(f"\nSample data from {collection_name} (limited to 5 rows):")
        data = explorer.dump_collection(collection_name, limit=5)
        print(data)
        print(json.dumps(data, indent=2))
    else:
        print("No collections found.")

if __name__ == "__main__":
    main()
