"""
Process failed AC constituencies using AI interpretation
Extracts local body mappings from raw Wikipedia text
"""

import json
import sys
import os

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except:
        pass


def load_scrape_results():
    """Load the scrape results"""
    with open('data/ac_local_body_complete.json', 'r', encoding='utf-8') as f:
        return json.load(f)


def extract_failed_constituencies(data):
    """Extract constituencies that failed to parse"""
    failed = []
    for ac in data['constituencies']:
        if not ac['success']:
            raw_text = ac.get('raw_text') or ''
            failed.append({
                'ac_number': ac['ac_number'],
                'ac_name': ac['ac_name'],
                'district': ac['district'],
                'url': ac['url'],
                'raw_text': raw_text[:4000] if raw_text else ''  # Limit text size
            })
    return failed


def create_ai_prompt(failed_acs):
    """Create a prompt for AI to extract local bodies from raw text"""
    
    prompt = """# Task: Extract Local Body Mappings from Wikipedia Text

For each Assembly Constituency below, extract the local self-governed segments (panchayats, municipalities, corporations) from the raw Wikipedia text.

## Output Format
Return a JSON array with this structure for each AC:
```json
{
  "ac_number": 10,
  "ac_name": "Azhikode",
  "local_bodies": [
    {"name": "Kannur Municipal Corporation", "type": "Municipal Corporation", "wards": "1-13, 54-55"},
    {"name": "Azhikode", "type": "Grama panchayat", "wards": "all"},
    ...
  ]
}
```

## Important Notes:
1. For split municipal corporations/municipalities, include the specific ward numbers
2. "wards": "all" means the entire local body is in this AC
3. Look for sections like "Local self-governed segments", "Composition", or similar
4. Include the taluk if mentioned

---

"""
    
    for ac in failed_acs:
        prompt += f"""
## AC {ac['ac_number']}: {ac['ac_name']} ({ac['district']})
URL: {ac['url']}

### Raw Text:
{ac['raw_text'][:3000]}

---
"""
    
    return prompt


def main():
    print("="*70)
    print("Preparing Failed Constituencies for AI Processing")
    print("="*70)
    
    # Load results
    data = load_scrape_results()
    print(f"\nTotal constituencies: {data['total_constituencies']}")
    print(f"Successful: {data['successful']}")
    print(f"Failed: {data['total_constituencies'] - data['successful']}")
    
    # Extract failed
    failed = extract_failed_constituencies(data)
    print(f"\nExtracted {len(failed)} failed constituencies for AI processing")
    
    # Show list
    print("\nFailed constituencies:")
    for ac in failed:
        print(f"  {ac['ac_number']:3d}. {ac['ac_name']:25s} | {ac['district']}")
    
    # Save failed list for reference
    failed_list = [{'ac_number': ac['ac_number'], 'ac_name': ac['ac_name'], 'district': ac['district'], 'url': ac['url']} for ac in failed]
    with open('data/failed_ac_list.json', 'w', encoding='utf-8') as f:
        json.dump(failed_list, f, indent=2, ensure_ascii=False)
    print(f"\nSaved failed list to data/failed_ac_list.json")
    
    # Create AI prompt - batch them in groups of 10
    batch_size = 10
    for i in range(0, len(failed), batch_size):
        batch = failed[i:i+batch_size]
        prompt = create_ai_prompt(batch)
        
        filename = f'data/ai_prompt_batch_{i//batch_size + 1}.md'
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(prompt)
        print(f"Created {filename} ({len(batch)} ACs)")
    
    print("\n" + "="*70)
    print("NEXT STEPS")
    print("="*70)
    print("""
1. Review the AI prompt files in data/ai_prompt_batch_*.md
2. Use AI (Gemini/Claude) to process each batch
3. The AI will return structured JSON with local body mappings
4. Merge the AI-processed results with the scraped ones
5. Then match local body names to database codes
    """)


if __name__ == "__main__":
    main()
