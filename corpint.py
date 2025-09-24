#!/usr/bin/env python3
"""
CorpINT - Corporate Intelligence Email Discovery Tool
Generates prioritized Google search queries for manual email discovery
Usage: python3 corpint.py -d domain.com
"""

import argparse

def generate_manual_searches(domain):
    """Generate prioritized Google searches for manual execution"""
    
    priority_searches = [
        # High-value searches (do these first)
        {
            'query': f'site:{domain} "@{domain}"',
            'description': 'Direct email search on domain',
            'priority': 'HIGH'
        },
        {
            'query': f'site:linkedin.com "{domain}"',
            'description': 'LinkedIn profiles and company pages',
            'priority': 'HIGH'
        },
        {
            'query': f'site:{domain} intitle:"contact"',
            'description': 'Contact pages on domain',
            'priority': 'HIGH'
        },
        {
            'query': f'site:{domain} intitle:"team" OR intitle:"staff" OR intitle:"about"',
            'description': 'Team and staff pages',
            'priority': 'HIGH'
        },
        {
            'query': f'"{domain}" email OR contact OR mail',
            'description': 'General email mentions',
            'priority': 'MEDIUM'
        },
        {
            'query': f'site:{domain} filetype:pdf',
            'description': 'PDF documents (often contain emails)',
            'priority': 'MEDIUM'
        },
        {
            'query': f'site:github.com "{domain}"',
            'description': 'GitHub repositories and profiles',
            'priority': 'MEDIUM'
        },
        {
            'query': f'site:twitter.com "{domain}"',
            'description': 'Twitter mentions and profiles',
            'priority': 'MEDIUM'
        },
        {
            'query': f'intext:"@{domain}"',
            'description': 'Any page mentioning domain emails',
            'priority': 'MEDIUM'
        },
        {
            'query': f'site:indeed.com "{domain}" OR site:glassdoor.com "{domain}"',
            'description': 'Job boards (employee info)',
            'priority': 'LOW'
        },
        {
            'query': f'site:researchgate.net "{domain}" OR site:academia.edu "{domain}"',
            'description': 'Academic platforms',
            'priority': 'LOW'
        },
        {
            'query': f'"{domain}" whois contact',
            'description': 'Domain registration information',
            'priority': 'LOW'
        }
    ]
    
    return priority_searches

def main():
    parser = argparse.ArgumentParser(
        description="CorpINT - Corporate Intelligence Email Discovery Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 corpint.py -d microsoft.com
  python3 corpint.py -d example.com
  python3 corpint.py -d company.org

This tool generates prioritized Google search queries to help you
discover email addresses associated with a target domain.
        """
    )
    
    parser.add_argument('-d', '--domain', required=True,
                       help='Target domain to generate searches for')
    
    args = parser.parse_args()
    
    domain = args.domain.lower().strip()
    if domain.startswith('http://') or domain.startswith('https://'):
        from urllib.parse import urlparse
        domain = urlparse(domain).netloc
    if domain.startswith('www.'):
        domain = domain[4:]
    
    searches = generate_manual_searches(domain)
    
    print(f"CorpINT - Corporate Intelligence Email Discovery Tool")
    print(f"=" * 50)
    print(f"Target domain: {domain}")
    print(f"Total searches: {len(searches)}")
    print(f"=" * 50)
    
    # Group by priority
    priorities = {'HIGH': [], 'MEDIUM': [], 'LOW': []}
    for search in searches:
        priorities[search['priority']].append(search)
    
    for priority in ['HIGH', 'MEDIUM', 'LOW']:
        if priorities[priority]:
            print(f"\n{priority} PRIORITY SEARCHES:")
            print("-" * (len(priority) + 18))
            
            for i, search in enumerate(priorities[priority], 1):
                print(f"\n{i}. {search['description']}")
                print(f"   Query: {search['query']}")
                print(f"   URL: https://www.google.com/search?q={search['query'].replace(' ', '+').replace(':', '%3A').replace('"', '%22')}")
    
    print(f"\n{'=' * 50}")
    print("INSTRUCTIONS:")
    print("=" * 50)
    print("1. Start with HIGH priority searches")
    print("2. Copy and paste each query into Google")
    print("3. Look through results for email addresses")
    print("4. Check contact pages, PDFs, and profiles")
    print("5. Save any found emails to a file")
    print("\nTip: Use browser's 'Find' feature (Ctrl+F) to search for '@' on result pages")

if __name__ == "__main__":
    main()