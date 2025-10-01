# save as upload_sample_data.py
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
import json
from datetime import datetime

# Sample city services data
sample_documents = [
    {
        "id": "1",
        "service_type": "waste_management",
        "title": "Trash Pickup Schedule",
        "content": "Trash pickup occurs twice weekly in Manhattan. Monday and Thursday for odd-numbered addresses, Tuesday and Friday for even-numbered addresses. Place bins curbside by 7 AM.",
        "category": "sanitation",
        "last_updated": datetime.now().isoformat()
    },
    {
        "id": "2", 
        "service_type": "permits",
        "title": "Business Permit Application",
        "content": "To obtain a business permit, submit Form BP-101 with required documentation including business registration, insurance certificate, and zoning compliance. Processing takes 10-15 business days.",
        "category": "licensing",
        "last_updated": datetime.now().isoformat()
    },
    {
        "id": "3",
        "service_type": "emergency",
        "title": "Emergency Alert System",
        "content": "NYC Emergency Management provides real-time alerts for weather emergencies, public safety incidents, and service disruptions via NotifyNYC. Sign up at nyc.gov/notifynyc.",
        "category": "safety",
        "last_updated": datetime.now().isoformat()
    },
    {
        "id": "4",
        "service_type": "parks",
        "title": "Park Hours and Amenities",
        "content": "Central Park is open from 6 AM to 1 AM daily. Facilities include playgrounds, sports courts, and walking paths. Dog runs are available in designated areas.",
        "category": "recreation",
        "last_updated": datetime.now().isoformat()
    }
]

# Upload documents
search_client = SearchClient(endpoint=search_endpoint, index_name=index_name, credential=AzureKeyCredential(search_key))
result = search_client.upload_documents(documents=sample_documents)
print(f"Uploaded {len(sample_documents)} documents to search index")