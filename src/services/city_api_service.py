# save as src/services/city_api_service.py
from datetime import datetime, timedelta
import random
from typing import Dict, List, Optional

class CityAPIService:
    """Mock service simulating city API integrations."""
    
    def __init__(self):
        # Mock data for demonstration
        self.permit_processing_times = {
            "business": "10-15 business days",
            "construction": "20-30 business days", 
            "event": "5-10 business days",
            "street": "15-20 business days"
        }
        
        self.emergency_alerts = [
            {
                "id": "alert_001",
                "type": "weather",
                "severity": "advisory",
                "title": "Winter Weather Advisory",
                "message": "Light snow expected tonight. Use caution when traveling.",
                "area": "All 5 Boroughs",
                "expires": (datetime.now() + timedelta(hours=12)).isoformat()
            }
        ]

    def get_permit_info(self, permit_type: str) -> Dict:
        """Get permit application information."""
        processing_time = self.permit_processing_times.get(permit_type, "Contact 311 for information")
        
        return {
            "permit_type": permit_type,
            "processing_time": processing_time,
            "required_documents": [
                "Completed application form",
                "Government-issued ID",
                "Proof of insurance (if applicable)",
                "Site plan (for construction permits)"
            ],
            "fees": "Varies by permit type - see fee schedule",
            "contact": "Call 311 or visit nyc.gov/permits"
        }

    def get_emergency_alerts(self, area: Optional[str] = None) -> List[Dict]:
        """Get current emergency alerts."""
        alerts = self.emergency_alerts
        if area:
            alerts = [alert for alert in alerts if area.lower() in alert["area"].lower()]
        return alerts

    def get_park_info(self, park_name: str) -> Dict:
        """Get park information and hours."""
        # Mock park data
        parks_db = {
            "central park": {
                "name": "Central Park",
                "hours": "6:00 AM - 1:00 AM daily",
                "amenities": ["Playgrounds", "Sports courts", "Dog runs", "Walking paths", "Lakes"],
                "special_notes": "Some areas may have restricted hours"
            },
            "prospect park": {
                "name": "Prospect Park", 
                "hours": "5:00 AM - 1:00 AM daily",
                "amenities": ["Zoo", "Lake", "Sports fields", "Playgrounds", "Concert venues"],
                "special_notes": "Zoo has separate admission fee"
            }
        }
        
        park_key = park_name.lower()
        return parks_db.get(park_key, {
            "name": park_name,
            "hours": "Varies - contact Parks Department",
            "amenities": ["Contact Parks Department for details"],
            "special_notes": "Call 311 for specific park information"
        })