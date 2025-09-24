# CorpINT - Corporate Intelligence Email Discovery Tool

A lightweight Python tool that generates prioritized Google search queries to help you discover email addresses associated with a target domain. Perfect for corporate intelligence gathering, penetration testing, and security research.

## 🎯 Features

- **Simple Usage**: Just run `python3 corpint.py -d domain.com`
- **Prioritized Search Queries**: High/Medium/Low priority searches for efficient results
- **Ready-to-Use URLs**: Direct Google search links - just click and search
- **No Rate Limiting**: Manual approach avoids Google's automated search blocks
- **Comprehensive Coverage**: 12 specialized search patterns covering:
  - Direct domain email searches
  - Social media platforms (LinkedIn, Twitter, GitHub)
  - Contact and team pages
  - Document searches (PDFs)
  - Job boards and academic platforms
  - Domain registration info

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/Lokii-git/CorpINT.git
cd CorpINT

# Run the tool
python3 corpint.py -d microsoft.com
```

## 📋 Usage

### Basic Usage
```bash
python3 corpint.py -d microsoft.com
```

**💡 Pro Tip**: If using Kali Linux, use Ctrl+Left Click to open the URLs directly in your default browser!

### Example Output
```
CorpINT Lite - Manual Search Queries
==================================================
Target domain: microsoft.com
Total searches: 12
==================================================

HIGH PRIORITY SEARCHES:
----------------------

1. Direct email search on domain
   Query: site:microsoft.com "@microsoft.com"
   URL: https://www.google.com/search?q=site%3Amicrosoft.com+%22@microsoft.com%22

2. LinkedIn profiles and company pages
   Query: site:linkedin.com "microsoft.com"
   URL: https://www.google.com/search?q=site%3Alinkedin.com+%22microsoft.com%22
```

## 🔍 Search Strategy

### High Priority Searches (Start Here)
1. **Direct Email Search**: `site:domain.com "@domain.com"`
2. **LinkedIn Profiles**: `site:linkedin.com "domain.com"`  
3. **Contact Pages**: `site:domain.com intitle:"contact"`
4. **Team/Staff Pages**: `site:domain.com intitle:"team" OR intitle:"staff"`

### Medium Priority Searches
5. **General Mentions**: `"domain.com" email OR contact OR mail`
6. **PDF Documents**: `site:domain.com filetype:pdf`
7. **GitHub Repos**: `site:github.com "domain.com"`
8. **Twitter Mentions**: `site:twitter.com "domain.com"`

### Low Priority Searches  
9. **Job Boards**: `site:indeed.com "domain.com"`
10. **Academic Platforms**: `site:researchgate.net "domain.com"`
11. **Domain Registration**: `"domain.com" whois contact`

## 💡 Tips for Best Results

1. **Start with High Priority**: These searches typically yield the most results
2. **Use Browser Find**: Press `Ctrl+F` and search for `@` on result pages
3. **Check Contact Pages**: Look for dedicated contact/team/about pages
4. **Examine PDFs**: Company documents often contain email addresses
5. **Save Results**: Keep a text file of discovered emails as you go

## 📊 Why This Approach Works

- **Avoids Rate Limiting**: Manual searches don't trigger Google's automated blocking
- **Higher Quality Results**: Human review catches context that automated tools miss  
- **Prioritized Efficiency**: Focus on high-value searches first
- **Educational**: Learn advanced Google dorking techniques
- **Reliable**: Works consistently without technical failures

## ⚖️ Legal and Ethical Use

This tool is intended for:
- ✅ Authorized penetration testing
- ✅ Corporate asset discovery (with permission)
- ✅ Bug bounty programs
- ✅ Security research
- ✅ Educational purposes

**Important**: Always ensure you have proper authorization before researching any domain. Respect terms of service and applicable laws.

## 🛠️ Requirements

- Python 3.6+
- No additional dependencies required!

## 📁 Project Structure

```
CorpINT/
├── corpint.py          # Main application
├── requirements.txt    # Dependencies (minimal)
├── README.md          # This file
└── LICENSE            # MIT License
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Add new search patterns
- Improve query prioritization
- Add new platforms to search
- Enhance documentation

## 📄 License

MIT License - see LICENSE file for details.

## 🔗 Related Tools

If you like CorpINT, you might also be interested in:
- [CrossLinked](https://github.com/m8r0wn/CrossLinked) - LinkedIn employee enumeration
- [theHarvester](https://github.com/laramies/theHarvester) - Email and subdomain discovery
- [Hunter.io](https://hunter.io/) - Commercial email finding service

## ⭐ Support

If this tool helps you, please give it a star! ⭐

---

**Disclaimer**: This tool is for educational and authorized testing purposes only. Users are responsible for complying with applicable laws and terms of service.