#!/usr/bin/env python3
"""
Full re-scan of Discord JSON export files.
Extracts all message content, identifies topics, and compares against documented topics.
"""
import json
import os
import re
from collections import defaultdict
from pathlib import Path

DISCORD_ROOT = Path("/mnt/c/DiscordExport/CanaDAO🇨🇦/")
OUTPUT_FILE = Path("/home/mdear/workspaces/git/liquidvote/.github/docs/raw_extracts/RESCAN_TOPICS.md")

# Topics already well-covered in documentation
KNOWN_TOPICS = {
    "liquid democracy", "liquidfeedback", "schulze", "delegation", "voting",
    "verusid", "verus", "pbaas", "fractal", "autochain", "zk-snark", "zero knowledge",
    "secret ballot", "shadow parliament", "e-learning", "gamification", "qualification",
    "database", "postgresql", "chainifydb", "wlc", "worm",
    "aragon", "snapshot", "vocdoni", "radix", "aergo", "ethereum", "bridge",
    "identity", "kyc", "did", "verifiable credential", "badge",
    "foam", "geolocation", "geofencing", "jurisdiction",
    "self-funding", "mining", "mobile mining",
    "accessibility", "wcag", "aoda", "braille", "screen reader",
    "node hosting", "home hosting", "censorship resistance",
    "angular", "typescript", "cordova", "django", "python",
    "kyle kemper", "canadao", "founding",
    "decoy ballot", "coercion", "liveness", "dead person",
    "ai video", "synthesia", "heygen", "courseware",
    "nft", "merch", "token", "treasury",
    "content moderation", "fake news",
    "delegation depth", "radioactive decay",
    "stress testing", "smallbank", "tpc-c", "chaos monkey",
    "bill feed", "rss", "government legislation",
    "privacy", "metadata", "de-anonymization",
    "falcon", "quantum", "post-quantum",
    "multisig", "key recovery", "vaulting",
    "the graph", "graphql", "indexer",
}

def extract_messages_from_json(json_path):
    """Extract all messages from a Discord export JSON file."""
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        messages = []
        if isinstance(data, dict):
            msg_list = data.get('messages', [])
        elif isinstance(data, list):
            msg_list = data
        else:
            return []
        
        for msg in msg_list:
            content = msg.get('content', '')
            author = msg.get('author', {})
            author_name = author.get('name', 'Unknown') if isinstance(author, dict) else str(author)
            timestamp = msg.get('timestamp', '')
            
            # Also check embeds
            embeds = msg.get('embeds', [])
            embed_text = ''
            for embed in embeds:
                if isinstance(embed, dict):
                    embed_text += ' ' + embed.get('title', '') + ' ' + embed.get('description', '')
            
            # Check attachments
            attachments = msg.get('attachments', [])
            attachment_names = [a.get('fileName', '') for a in attachments if isinstance(a, dict)]
            
            if content or embed_text:
                messages.append({
                    'author': author_name,
                    'timestamp': timestamp,
                    'content': content,
                    'embeds': embed_text.strip(),
                    'attachments': attachment_names
                })
        
        return messages
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        return []

def scan_all_channels():
    """Scan all channels and extract messages."""
    all_channels = {}
    total_messages = 0
    
    for channel_dir in sorted(DISCORD_ROOT.iterdir()):
        if not channel_dir.is_dir():
            continue
        
        channel_name = channel_dir.name
        channel_messages = []
        
        for json_file in channel_dir.glob('*.json'):
            msgs = extract_messages_from_json(json_file)
            channel_messages.extend(msgs)
        
        if channel_messages:
            # Sort by timestamp
            channel_messages.sort(key=lambda m: m.get('timestamp', ''))
            all_channels[channel_name] = channel_messages
            total_messages += len(channel_messages)
    
    return all_channels, total_messages

def extract_topics_from_messages(messages):
    """Extract key topic indicators from a list of messages."""
    topics = defaultdict(int)
    keywords = defaultdict(list)
    
    # Topic detection patterns
    patterns = {
        # Governance & Political
        'ranked ballot / proportional representation': r'(?:ranked ballot|proportional|FPTP|first.past|electoral reform|mixed member)',
        'direct democracy vs representative': r'(?:direct democracy|representative democracy|athenian|swiss model)',
        'constitutional change': r'(?:constitution|constitutional|charter|bill of rights|notwithstanding)',
        'municipal governance': r'(?:municipal|city council|mayor|ward|zoning|bylaw)',
        'indigenous governance': r'(?:indigenous|first nations?|inuit|metis|treaty|reconciliation|UNDRIP)',
        'citizen assembly': r'(?:citizen.?s? assembly|sortition|jury|random selection|deliberative)',
        'recall mechanism': r'(?:recall|impeach|remove from office|no confidence)',
        'referendum': r'(?:referendum|plebiscite|ballot measure|initiative petition)',
        
        # Technical - Blockchain
        'merkle tree / proof': r'(?:merkle|hash tree|patricia trie|mmr|mountain range)',
        'consensus mechanism details': r'(?:proof of work|proof of stake|dpos|pbft|raft|tendermint)',
        'smart contract comparison': r'(?:smart contract|solidity|scrypto|smart transaction)',
        'layer 2 / rollup': r'(?:layer 2|l2|rollup|optimistic|zk-rollup|lightning)',
        'interoperability / IBC': r'(?:interoperab|cross.chain|IBC|atomic swap|bridge)',
        'wallet / key management': r'(?:wallet|private key|seed phrase|mnemonic|hardware wallet|ledger)',
        'gas / fees': r'(?:gas fee|transaction fee|fee market|eip-1559|fee pool)',
        'oracle': r'(?:oracle|chainlink|off.chain data|price feed)',
        'DAG / tangle': r'(?:\bDAG\b|tangle|IOTA|nano|block lattice)',
        
        # Technical - Software
        'rust / systems programming': r'(?:\bRust\b|cargo|tokio|async.await|systems programming)',
        'lua / scripting': r'(?:\bLua\b|scripting|luajit)',
        'API design / REST / GraphQL': r'(?:REST|graphql|API design|endpoint|swagger|openapi)',
        'microservices / architecture': r'(?:microservice|monolith|event.driven|message queue|kafka|rabbitmq)',
        'CI/CD / DevOps': r'(?:CI.?CD|github actions?|jenkins|docker|kubernetes|k8s|helm|terraform)',
        'testing strategy': r'(?:unit test|integration test|e2e|end.to.end|TDD|BDD|property.based)',
        'UI/UX design': r'(?:UI.?UX|user experience|wireframe|mockup|prototype|figma|sketch)',
        'responsive design / PWA': r'(?:responsive|progressive web|PWA|service worker|offline)',
        'internationalization': r'(?:i18n|internationali[sz]|locali[sz]|translation|bilingual|multilingual|french)',
        
        # Identity & Privacy
        'biometric': r'(?:biometric|fingerprint|face recognition|iris scan|worldcoin)',
        'sybil resistance': r'(?:sybil|sock puppet|fake account|bot detection|proof of person)',
        'data sovereignty': r'(?:data sovereignty|data ownership|GDPR|PIPEDA|privacy act|data protection)',
        'anonymity vs pseudonymity': r'(?:anonymity|pseudonym|nym|unlinkab)',
        
        # Social & Community
        'onboarding / UX for non-technical': r'(?:onboarding|non.technical|grandma|elderly|digital literacy|user friendly)',
        'community governance / DAO tooling': r'(?:\bDAO\b|decentrali[sz]ed autonomous|snapshot|moloch|governor)',
        'moderation / content policy': r'(?:moderat|content polic|hate speech|misinformation|disinformation|troll)',
        'incentive design / tokenomics': r'(?:tokenomic|incentive design|game theory|mechanism design|reward)',
        'legal framework': r'(?:legal framework|regulation|compliance|elections act|elections canada|chief electoral)',
        'partnership': r'(?:partnership|partner|collaborat|MOU|memorandum)',
        'plexus': r'(?:plexus|gregory arago)',
        'vote smash': r'(?:vote.?smash)',
        'represent.me': r'(?:represent\.me|represent me)',
        'decidim': r'(?:decidim)',
        'google votes': r'(?:google votes?)',
        'blockchain association': r'(?:blockchain association)',
        
        # Education
        'prerequisite system': r'(?:prerequisit|unlock|gating|progressive|qualification tree)',
        'video production / AI narration': r'(?:video product|narrat|text.to.speech|avatar|synthesia|heygen|signapse)',
        'curriculum design': r'(?:curriculum|syllabus|learning objective|bloom.s taxonomy|pedagogy)',
        'credential portability': r'(?:credential portab|open badge|micro.credential|digital diploma)',
        
        # Scalability & Infrastructure  
        'load testing': r'(?:load test|benchmark|throughput|latency|TPS|transactions per second)',
        'data migration': r'(?:data migration|import|export|ETL|schema migration)',
        'backup / disaster recovery': r'(?:backup|disaster recover|failover|redundancy|high availability)',
        'IPFS / distributed storage': r'(?:IPFS|interplanetary|distributed storage|pinning|filecoin)',
        
        # Specific Projects / People
        'blain cellars / calgary': r'(?:blain|cellars|calgary|wildrose|UPC)',
        'gramma.*j / judy': r'(?:gramma|judy|meeting notes)',
        'navid / mangrovesdb': r'(?:navid|mangrovesdb|mangroves)',
        'deeehm / dev': r'(?:deeehm)',
        'miketout / toutonghi': r'(?:miketout|toutonghi|mike t)',
        'british columbia focus': r'(?:british col|BC (?:election|province|municipal)|victoria|surrey|kelowna)',
        'alberta focus': r'(?:alberta|edmonton|red deer|lethbridge)',
        'ontario focus': r'(?:ontario|toronto|ottawa|hamilton|windsor)',
        'quebec / bilingual': r'(?:quebec|qu[eé]bec|french.language|bilingual|francophone)',
    }
    
    all_text = ' '.join([m['content'] + ' ' + m.get('embeds', '') for m in messages]).lower()
    
    for topic, pattern in patterns.items():
        matches = re.findall(pattern, all_text, re.IGNORECASE)
        if matches:
            topics[topic] = len(matches)
            # Get sample messages
            for m in messages:
                text = m['content'] + ' ' + m.get('embeds', '')
                if re.search(pattern, text, re.IGNORECASE):
                    keywords[topic].append({
                        'author': m['author'],
                        'timestamp': m['timestamp'][:10] if m['timestamp'] else '?',
                        'snippet': text[:200]
                    })
    
    return topics, keywords

def main():
    print("Scanning all Discord channels...")
    all_channels, total_messages = scan_all_channels()
    print(f"Found {len(all_channels)} channels with {total_messages} total messages")
    
    # Global topic analysis
    global_topics = defaultdict(int)
    global_keywords = defaultdict(list)
    channel_topics = {}
    
    for channel_name, messages in all_channels.items():
        topics, keywords = extract_topics_from_messages(messages)
        channel_topics[channel_name] = (topics, keywords, len(messages))
        for topic, count in topics.items():
            global_topics[topic] += count
            global_keywords[topic].extend(keywords[topic][:3])  # limit samples
    
    # Generate report
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("# Discord Re-Scan: Topic Inventory\n\n")
        f.write(f"**Scan Date:** {__import__('datetime').datetime.now().isoformat()[:19]}\n")
        f.write(f"**Channels Scanned:** {len(all_channels)}\n")
        f.write(f"**Total Messages:** {total_messages}\n\n")
        
        f.write("---\n\n")
        f.write("## Global Topic Frequency (sorted by mention count)\n\n")
        f.write("| Topic | Mentions | Top Channels | Sample Authors |\n")
        f.write("|-------|----------|-------------|----------------|\n")
        
        for topic, count in sorted(global_topics.items(), key=lambda x: -x[1]):
            # Find top channels for this topic
            top_channels = []
            for ch_name, (ch_topics, _, _) in channel_topics.items():
                if topic in ch_topics:
                    top_channels.append((ch_name, ch_topics[topic]))
            top_channels.sort(key=lambda x: -x[1])
            top_ch_str = ', '.join([f"{c[0]} ({c[1]})" for c in top_channels[:3]])
            
            # Sample authors
            authors = list(set([kw['author'] for kw in global_keywords[topic][:5]]))
            author_str = ', '.join(authors[:3])
            
            f.write(f"| {topic} | {count} | {top_ch_str} | {author_str} |\n")
        
        f.write("\n---\n\n")
        f.write("## Channel-by-Channel Summary\n\n")
        
        for channel_name in sorted(all_channels.keys()):
            messages = all_channels[channel_name]
            topics, keywords, msg_count = channel_topics[channel_name]
            
            if not topics:
                continue
                
            f.write(f"### {channel_name} ({msg_count} messages)\n\n")
            
            # Date range
            dates = [m['timestamp'][:10] for m in messages if m.get('timestamp')]
            if dates:
                f.write(f"**Date range:** {min(dates)} to {max(dates)}\n\n")
            
            for topic, count in sorted(topics.items(), key=lambda x: -x[1]):
                samples = keywords[topic][:2]
                sample_strs = []
                for s in samples:
                    snippet = s['snippet'][:120].replace('|', '\\|').replace('\n', ' ')
                    sample_strs.append(f"[{s['author']}, {s['timestamp']}]: {snippet}")
                f.write(f"- **{topic}** ({count} mentions)\n")
                for ss in sample_strs:
                    f.write(f"  - {ss}\n")
            f.write("\n")
        
        # Identify potentially missing topics
        f.write("---\n\n")
        f.write("## Potentially Under-Documented Topics\n\n")
        f.write("Topics with significant discussion (5+ mentions) that may need better documentation coverage:\n\n")
        
        for topic, count in sorted(global_topics.items(), key=lambda x: -x[1]):
            if count >= 5:
                # Check if any word in the topic matches known topics
                topic_words = set(topic.lower().split())
                topic_lower = topic.lower()
                is_known = False
                for kt in KNOWN_TOPICS:
                    if kt in topic_lower or topic_lower in kt:
                        is_known = True
                        break
                
                if not is_known:
                    top_channels = []
                    for ch_name, (ch_topics, _, _) in channel_topics.items():
                        if topic in ch_topics:
                            top_channels.append((ch_name, ch_topics[topic]))
                    top_channels.sort(key=lambda x: -x[1])
                    
                    f.write(f"### ⚠️ {topic} ({count} mentions)\n")
                    f.write(f"**Top channels:** {', '.join([f'{c[0]} ({c[1]})' for c in top_channels[:5]])}\n\n")
                    
                    # Show sample messages
                    for kw in global_keywords[topic][:3]:
                        snippet = kw['snippet'][:200].replace('\n', ' ')
                        f.write(f"> [{kw['author']}, {kw['timestamp']}]: {snippet}\n\n")
    
    print(f"Report written to {OUTPUT_FILE}")
    print(f"\nTop 20 topics by mention count:")
    for topic, count in sorted(global_topics.items(), key=lambda x: -x[1])[:20]:
        print(f"  {count:4d}  {topic}")

if __name__ == '__main__':
    main()
