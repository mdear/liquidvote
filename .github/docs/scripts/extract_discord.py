#!/usr/bin/env python3
"""
Extract Discord export JSON files into readable chronological text files.
Groups messages by channel and provides a master chronological index.
"""
import json
import os
import sys
from datetime import datetime
from pathlib import Path

EXPORT_ROOT = "/mnt/c/DiscordExport/CanaDAO\U0001f1e8\U0001f1e6"
OUTPUT_DIR = "/home/mdear/workspaces/git/liquidvote/.github/docs/raw_extracts"

def extract_messages_from_json(json_path):
    """Extract messages from a single JSON file."""
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        print(f"  ERROR reading {json_path}: {e}", file=sys.stderr)
        return None, []
    
    channel_info = data.get('channel', {})
    channel_name = channel_info.get('name', 'unknown')
    category = channel_info.get('category', 'uncategorized')
    
    messages = []
    for msg in data.get('messages', []):
        if msg.get('type') in ('Default', 'Reply', 'SlashCommand'):
            author = msg.get('author', {})
            content = msg.get('content', '').strip()
            if not content and not msg.get('embeds') and not msg.get('attachments'):
                continue
            
            timestamp = msg.get('timestamp', '')
            
            # Handle embeds
            embed_text = ''
            for embed in msg.get('embeds', []):
                title = embed.get('title', '')
                desc = embed.get('description', '')
                url = embed.get('url', '')
                if title or desc:
                    embed_text += f"\n  [EMBED: {title}] {desc[:500]}"
                if url:
                    embed_text += f"\n  [URL: {url}]"
            
            # Handle attachments
            attach_text = ''
            for att in msg.get('attachments', []):
                fname = att.get('fileName', '')
                url = att.get('url', '')
                attach_text += f"\n  [ATTACHMENT: {fname}]"
            
            # Handle references (replies)
            ref_text = ''
            ref = msg.get('reference', {})
            if ref and ref.get('messageId'):
                ref_text = f" [replying to msg {ref['messageId']}]"
            
            messages.append({
                'timestamp': timestamp,
                'author': author.get('nickname') or author.get('name', 'Unknown'),
                'content': content,
                'embed_text': embed_text,
                'attach_text': attach_text,
                'ref_text': ref_text,
                'channel': channel_name,
                'category': category,
                'msg_id': msg.get('id', ''),
                'is_pinned': msg.get('isPinned', False),
            })
    
    return {
        'name': channel_name,
        'category': category,
        'id': channel_info.get('id', ''),
    }, messages


def format_messages(messages):
    """Format messages into readable text."""
    lines = []
    for msg in messages:
        ts = msg['timestamp'][:19] if msg['timestamp'] else 'unknown-time'
        pin = ' 📌' if msg['is_pinned'] else ''
        header = f"[{ts}] {msg['author']}{msg['ref_text']}{pin}:"
        lines.append(header)
        if msg['content']:
            for line in msg['content'].split('\n'):
                lines.append(f"  {line}")
        if msg['embed_text']:
            lines.append(msg['embed_text'])
        if msg['attach_text']:
            lines.append(msg['attach_text'])
        lines.append('')
    return '\n'.join(lines)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    all_messages = []
    channel_data = {}
    
    # Find all JSON files
    json_files = sorted(Path(EXPORT_ROOT).rglob('*.json'))
    # Filter out files inside _Files subdirectories (those are attachment metadata)
    json_files = [f for f in json_files if '_Files' not in str(f)]
    
    print(f"Found {len(json_files)} JSON files to process")
    
    for jf in json_files:
        channel_dir = jf.parent.name
        ch_info, messages = extract_messages_from_json(str(jf))
        if not messages:
            continue
        
        # Group by channel directory name
        if channel_dir not in channel_data:
            channel_data[channel_dir] = {
                'info': ch_info,
                'messages': [],
                'json_files': []
            }
        channel_data[channel_dir]['messages'].extend(messages)
        channel_data[channel_dir]['json_files'].append(str(jf))
        all_messages.extend(messages)
    
    # Sort each channel's messages by timestamp
    for ch in channel_data.values():
        ch['messages'].sort(key=lambda m: m['timestamp'])
    
    # Write per-channel files
    for ch_dir, ch in sorted(channel_data.items()):
        # Sanitize filename
        safe_name = ch_dir.replace('/', '_').replace('\\', '_')
        # Remove unicode emoji chars that might cause issues
        safe_name = ''.join(c for c in safe_name if c.isascii() or c in '-_. ')
        safe_name = safe_name.strip().replace(' ', '_')
        if not safe_name:
            safe_name = f"channel_{ch['info']['id']}"
        
        outpath = os.path.join(OUTPUT_DIR, f"{safe_name}.txt")
        
        header = f"Channel: {ch['info']['name']}\n"
        header += f"Category: {ch['info']['category']}\n"
        header += f"Message count: {len(ch['messages'])}\n"
        if ch['messages']:
            header += f"Date range: {ch['messages'][0]['timestamp'][:10]} to {ch['messages'][-1]['timestamp'][:10]}\n"
        header += f"Source files: {', '.join(ch['json_files'])}\n"
        header += "=" * 80 + "\n\n"
        
        with open(outpath, 'w', encoding='utf-8') as f:
            f.write(header)
            f.write(format_messages(ch['messages']))
        
        print(f"  Wrote {outpath} ({len(ch['messages'])} messages)")
    
    # Write master chronological index
    all_messages.sort(key=lambda m: m['timestamp'])
    
    outpath = os.path.join(OUTPUT_DIR, "_MASTER_CHRONOLOGICAL.txt")
    with open(outpath, 'w', encoding='utf-8') as f:
        f.write("MASTER CHRONOLOGICAL INDEX - ALL CHANNELS\n")
        f.write(f"Total messages: {len(all_messages)}\n")
        if all_messages:
            f.write(f"Date range: {all_messages[0]['timestamp'][:10]} to {all_messages[-1]['timestamp'][:10]}\n")
        f.write("=" * 80 + "\n\n")
        
        for msg in all_messages:
            ts = msg['timestamp'][:19] if msg['timestamp'] else 'unknown-time'
            pin = ' 📌' if msg['is_pinned'] else ''
            ch = msg['channel']
            header = f"[{ts}] #{ch} | {msg['author']}{msg['ref_text']}{pin}:"
            f.write(header + '\n')
            if msg['content']:
                for line in msg['content'].split('\n'):
                    f.write(f"  {line}\n")
            if msg['embed_text']:
                f.write(msg['embed_text'] + '\n')
            if msg['attach_text']:
                f.write(msg['attach_text'] + '\n')
            f.write('\n')
    
    print(f"\nWrote master chronological file: {outpath} ({len(all_messages)} messages)")
    
    # Write channel summary
    summary_path = os.path.join(OUTPUT_DIR, "_CHANNEL_SUMMARY.txt")
    with open(summary_path, 'w', encoding='utf-8') as f:
        f.write("CHANNEL SUMMARY\n")
        f.write("=" * 80 + "\n\n")
        for ch_dir, ch in sorted(channel_data.items(), key=lambda x: x[1]['messages'][0]['timestamp'] if x[1]['messages'] else ''):
            msgs = ch['messages']
            f.write(f"Channel: {ch['info']['name']} (Category: {ch['info']['category']})\n")
            f.write(f"  Messages: {len(msgs)}\n")
            if msgs:
                f.write(f"  Date range: {msgs[0]['timestamp'][:10]} to {msgs[-1]['timestamp'][:10]}\n")
            f.write(f"  Directory: {ch_dir}\n\n")
    
    print(f"Wrote channel summary: {summary_path}")
    print(f"\nDone! Total messages extracted: {len(all_messages)}")


if __name__ == '__main__':
    main()
