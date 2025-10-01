# save as src/plugins/alerts_plugin.py
import semantic_kernel as sk
from semantic_kernel.functions import kernel_function as sk_function, kernel_parameter_metadata as sk_function_context_parameter
from src.services.city_api_service import CityAPIService

class AlertsPlugin:
    def __init__(self):
        self.city_api = CityAPIService()

    @sk_function(
        description="Get current emergency alerts for NYC",
        name="get_emergency_alerts"
    )
    @sk_function_context_parameter(
        name="area",
        description="Specific area or borough to check (optional)"
    )
    def get_emergency_alerts(self, area: str = "") -> str:
        """Get current emergency alerts."""
        try:
            alerts = self.city_api.get_emergency_alerts(area if area else None)
            
            if not alerts:
                return "There are currently no active emergency alerts for your area. For real-time updates, follow @NYCEmergencyMgmt on social media or sign up for NotifyNYC alerts at nyc.gov/notifynyc."
            
            response = "**Current Emergency Alerts:**\n\n"
            for alert in alerts:
                response += f"🚨 **{alert['title']}**\n"
                response += f"   **Type:** {alert['type'].title()}\n"
                response += f"   **Severity:** {alert['severity'].title()}\n" 
                response += f"   **Area:** {alert['area']}\n"
                response += f"   **Message:** {alert['message']}\n"
                response += f"   **Expires:** {alert['expires']}\n\n"
            
            response += "For more information and updates, visit nyc.gov/emergencymanagement or call 311."
            return response
            
        except Exception as e:
            return "I'm unable to retrieve emergency alerts right now. For immediate emergency information, call 911 or visit nyc.gov/emergencymanagement."

    @sk_function(
        description="Get information about NotifyNYC alert system",
        name="get_notify_nyc_info"
    )
    def get_notify_nyc_info(self) -> str:
        """Get information about signing up for NYC alerts."""
        return """**NotifyNYC - Official Emergency Notifications**

NotifyNYC is the City's official emergency communications program that sends notifications about emergencies and important City services.

**How to Sign Up:**
- Visit: nyc.gov/notifynyc
- Call: 311
- Text: "NYCEM" to 67283

**Alert Types:**
- Weather emergencies
- Transportation disruptions  
- Public safety incidents
- Health advisories
- Planned service outages

**Delivery Methods:**
- Text messages
- Phone calls
- Email notifications
- Mobile app notifications

**Languages Available:**
English, Spanish, Arabic, Bengali, Chinese (Traditional & Simplified), French, Haitian Creole, Korean, Russian, and Urdu.

Stay informed and stay safe with NotifyNYC!"""