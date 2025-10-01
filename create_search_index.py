# save as create_search_index.py
import json
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import *
from azure.core.credentials import AzureKeyCredential

# Configuration (replace with your values)


# Create index schema
fields = [
    SimpleField(name="id", type=SearchFieldDataType.String, key=True),
    SearchableField(name="service_type", type=SearchFieldDataType.String, filterable=True),
    SearchableField(name="title", type=SearchFieldDataType.String),
    SearchableField(name="content", type=SearchFieldDataType.String),
    SearchField(name="content_vector", type=SearchFieldDataType.Collection(SearchFieldDataType.Single),
               searchable=True, vector_search_dimensions=1536, vector_search_profile_name="default"),
    SimpleField(name="category", type=SearchFieldDataType.String, filterable=True),
    SimpleField(name="last_updated", type=SearchFieldDataType.DateTimeOffset)
]

# Vector search configuration
vector_search = VectorSearch(
    profiles=[VectorSearchProfile(name="default", algorithm_configuration_name="default")],
    algorithms=[HnswAlgorithmConfiguration(name="default")]
)

# Create the search index
index = SearchIndex(name=index_name, fields=fields, vector_search=vector_search)
client = SearchIndexClient(endpoint=search_endpoint, credential=AzureKeyCredential(search_key))
client.create_index(index)
print(f"Created search index: {index_name}")