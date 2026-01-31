import requests
import functools
from typing import List, Dict, Optional

API_URL = "https://cafenomad.tw/api/v1.2/cafes"

@functools.lru_cache(maxsize=1)
def _fetch_all_cafes() -> List[Dict]:
    """Fetches all cafes from Cafe Nomad API and caches them."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching cafes: {e}")
        return []

def search_cafes(city: str, district: Optional[str] = None, min_wifi_score: int = 0, has_socket: bool = False, keyword: str = "") -> List[Dict]:
    """
    Search for cafes in Taiwan based on criteria.

    Args:
        city: City name (e.g., "taipei", "kaohsiung"). Case insensitive.
        district: Optional district filter (e.g., "xinyi").
        min_wifi_score: Minimum WiFi rating (0-5).
        has_socket: If True, only return cafes with 'yes' or 'maybe' socket availability.
        keyword: Optional keyword to match against name or address.

    Returns:
        A list of cafe dictionaries (limit 10 to avoid token overflow).
    """
    all_cafes = _fetch_all_cafes()
    results = []
    
    city = city.lower()
    if district:
        district = district.lower()
    if keyword:
        keyword = keyword.lower()

    for cafe in all_cafes:
        # City check
        if cafe.get('city', '').lower() != city:
            continue
            
        # District check (often part of address)
        # CafeNomad API doesn't always have strict 'district' field, sometimes it's implied.
        # But let's check address if district is provided.
        address = cafe.get('address', '').lower()
        if district and district not in address:
            continue
            
        # Keyword check
        name = cafe.get('name', '').lower()
        if keyword and (keyword not in name and keyword not in address):
            continue
            
        # WiFi check (wifi is int or float usually, handle conversion)
        try:
            wifi = float(cafe.get('wifi', 0))
        except (ValueError, TypeError):
            wifi = 0
        if wifi < min_wifi_score:
            continue
            
        # Socket check (socket is string: 'yes', 'no', 'maybe')
        socket_status = cafe.get('socket', '').lower()
        if has_socket and socket_status == 'no':
            continue
            
        results.append({
            "name": cafe.get('name'),
            "wifi": cafe.get('wifi'),
            "seat": cafe.get('seat'),
            "quiet": cafe.get('quiet'),
            "socket": cafe.get('socket'),
            "address": cafe.get('address'),
            "url": cafe.get('url'),
            "limited_time": cafe.get('limited_time')
        })
        
        if len(results) >= 20:  # Hard limit for context window
            break
            
    return results

def get_cafe_details(name: str) -> str:
    """
    Get full details for a specific cafe by exact name.
    """
    all_cafes = _fetch_all_cafes()
    for cafe in all_cafes:
        if cafe.get('name') == name:
            return str(cafe)
    return "Cafe not found."
