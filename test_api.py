#!/usr/bin/env python3
"""
Simple test script to verify the API endpoints work correctly.
"""
import json
import requests
import time
import subprocess
import signal
import os

def test_api():
    # Start the Flask app
    print("Starting Flask app...")
    proc = subprocess.Popen(['python', 'app.py'], 
                           stdout=subprocess.PIPE, 
                           stderr=subprocess.PIPE)
    
    # Wait for server to start
    time.sleep(3)
    
    try:
        base_url = "http://127.0.0.1:5000"
        
        # Test GET /monsters
        print("Testing GET /monsters...")
        response = requests.get(f"{base_url}/monsters")
        print(f"Status: {response.status_code}")
        monsters = response.json()
        print(f"Monsters: {len(monsters)} found")
        for monster in monsters:
            print(f"  - {monster['name']}: ATK={monster['attack']}, DEF={monster['defense']}, HP={monster['hp']}, SPD={monster['speed']}")
        
        # Test POST /battles
        print("\nTesting POST /battles...")
        battle_data = {
            "monster1_id": monsters[0]['id'],
            "monster2_id": monsters[1]['id']
        }
        response = requests.post(f"{base_url}/battles", 
                               json=battle_data,
                               headers={'Content-Type': 'application/json'})
        print(f"Status: {response.status_code}")
        battle_result = response.json()
        print(f"Battle result: {battle_result['monster1']['name']} vs {battle_result['monster2']['name']}")
        print(f"Winner: {battle_result['winner']['name']}")
        
        # Test DELETE /battles
        print(f"\nTesting DELETE /battles/{battle_result['id']}...")
        response = requests.delete(f"{base_url}/battles/{battle_result['id']}")
        print(f"Status: {response.status_code}")
        delete_result = response.json()
        print(f"Result: {delete_result['message']}")
        
        print("\n✅ All API endpoints are working correctly!")
        
    except Exception as e:
        print(f"❌ Error testing API: {e}")
    finally:
        # Stop the Flask app
        print("\nStopping Flask app...")
        proc.terminate()
        proc.wait()

if __name__ == "__main__":
    test_api()