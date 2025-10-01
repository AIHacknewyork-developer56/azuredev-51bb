# save as src/plugins/scheduling_plugin.py
import semantic_kernel as sk
from semantic_kernel.functions import kernel_function as sk_function, kernel_parameter_metadata as sk_function_context_parameter
from datetime import datetime, timedelta
import re

class SchedulingPlugin:
    
    @sk_function(
        description="Get trash pickup schedule for an address",
        name="get_trash_schedule"
    )
    @sk_function_context_parameter(
        name="address",
        description="The street address to check pickup schedule for"
    )
    def get_trash_schedule(self, address: str) -> str:
        """Get trash pickup schedule based on address."""
        try:
            # Extract house number to determine odd/even
            house_match = re.search(r'(\d+)', address)
            if not house_match:
                return "Please provide a valid street address with a house number."
            
            house_number = int(house_match.group(1))
            is_odd = house_number % 2 == 1
            
            # Calculate next pickup dates
            today = datetime.now()
            days_ahead = []
            
            if is_odd:
                # Odd addresses: Monday and Thursday
                pickup_days = [0, 3]  # Monday=0, Thursday=3
            else:
                # Even addresses: Tuesday and Friday  
                pickup_days = [1, 4]  # Tuesday=1, Friday=4
            
            # Find next pickup dates
            for pickup_day in pickup_days:
                days_until = (pickup_day - today.weekday()) % 7
                if days_until == 0 and today.hour >= 7:  # If today but past 7AM, get next week
                    days_until = 7
                next_pickup = today + timedelta(days=days_until)
                days_ahead.append(next_pickup)
            
            days_ahead.sort()
            next_pickup = days_ahead[0]
            following_pickup = days_ahead[1] if len(days_ahead) > 1 else days_ahead[0] + timedelta(days=7)
            
            schedule_type = "odd-numbered" if is_odd else "even-numbered"
            pickup_days_text = "Monday and Thursday" if is_odd else "Tuesday and Friday"
            
            return f"""**Trash Pickup Schedule for {address}**

Since you have an {schedule_type} address, your trash pickup days are {pickup_days_text}.

**Next Pickup:** {next_pickup.strftime('%A, %B %d, %Y')}
**Following Pickup:** {following_pickup.strftime('%A, %B %d, %Y')}

**Important Reminders:**
- Place bins curbside by 7:00 AM on pickup day
- Use city-approved containers
- Separate recyclables from regular trash
- No pickup on major holidays (service delayed by one day)

For questions, call 311 or visit nyc.gov/sanitation"""
            
        except Exception as e:
            return "I'm sorry, I couldn't determine the pickup schedule. Please verify your address and try again, or call 311 for assistance."

    @sk_function(
        description="Get information about recycling schedule and guidelines",
        name="get_recycling_info"
    )
    def get_recycling_info(self) -> str:
        """Get recycling schedule and guidelines."""
        return """**NYC Recycling Information**

**Pickup Schedule:** Same days as regular trash pickup
**Collection Time:** Place bins out by 7:00 AM

**What to Recycle:**
- Paper: newspapers, magazines, office paper, cardboard
- Metal: cans, aluminum foil, small metal items  
- Glass: bottles and jars (any color)
- Plastic: bottles, containers, cups (look for recycling symbols)

**What NOT to Recycle:**
- Plastic bags (return to stores)
- Electronics (special collection events)
- Batteries (drop-off locations available)
- Food waste (compost if available in your area)

**Guidelines:**
- Rinse containers to remove food residue
- No need to remove labels
- Keep items loose in bins (no plastic bags)
- Place recycling in blue bins or clear bags

For more information, visit nyc.gov/recycle or call 311."""

    @sk_function(
        description="Check for service disruptions or holiday schedules",
        name="check_service_disruptions"
    )
    def check_service_disruptions(self) -> str:
        """Check for current service disruptions."""
        # In a real implementation, this would check an API for current disruptions
        holidays = [
            "New Year's Day", "Memorial Day", "Independence Day", 
            "Labor Day", "Thanksgiving Day", "Christmas Day"
        ]
        
        return f"""**Service Disruptions & Holiday Schedule**

**Current Status:** No major disruptions reported

**Holiday Schedule:**
Sanitation services are suspended on the following holidays:
{', '.join(holidays)}

**When holidays occur:**
- Service is delayed by one day for the rest of the week
- Check nyc.gov/sanitation for specific holiday schedules
- Sign up for text alerts at nyc.gov/notifynyc

**Weather-Related Delays:**
- Severe weather may cause delays
- Follow @NYCSanitation on social media for real-time updates
- Services resume as soon as safely possible

For current status updates, call 311 or visit nyc.gov/sanitation"""