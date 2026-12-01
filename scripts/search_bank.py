#!/usr/bin/env python3
"""
Cambridge 9618 Question Bank Search & Query Tool
Usage:
    python3 scripts/search_bank.py --paper 1 --year 2025
    python3 scripts/search_bank.py --query "assembly"
    python3 scripts/search_bank.py --stats
"""

import os
import json
import argparse

BANK_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER_JSON = os.path.join(BANK_DIR, "question_bank", "json", "question_bank_master.json")

def load_bank():
    if not os.path.exists(MASTER_JSON):
        print(f"Error: {MASTER_JSON} not found. Run scripts/build_question_bank.py first.")
        return []
    with open(MASTER_JSON, 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    parser = argparse.ArgumentParser(description="Query the Cambridge 9618 Question Bank")
    parser.add_argument("--paper", type=int, choices=[1, 2, 3, 4], help="Filter by Paper (1, 2, 3, 4)")
    parser.add_argument("--year", type=int, help="Filter by Year (e.g. 2024, 2025, 2026)")
    parser.add_argument("--query", type=str, help="Search for keyword inside Question or Mark Scheme text")
    parser.add_argument("--stats", action="store_true", help="Print overall statistics of the question bank")

    args = parser.parse_args()
    bank = load_bank()
    if not bank:
        return

    if args.stats:
        print(f"\n📊 CAMBRIDGE 9618 QUESTION BANK STATS:")
        print(f"Total Exam Sets: {len(bank)}")
        by_paper = {}
        by_year = {}
        for item in bank:
            p = item['paper']
            y = item['year']
            by_paper[p] = by_paper.get(p, 0) + 1
            by_year[y] = by_year.get(y, 0) + 1
        print("Breakdown by Paper:")
        for p in sorted(by_paper.keys()):
            print(f"  - Paper {p}: {by_paper[p]} sets")
        print("Breakdown by Year:")
        for y in sorted(by_year.keys()):
            print(f"  - Year {y}: {by_year[y]} sets")
        return

    results = bank
    if args.paper:
        results = [r for r in results if r['paper'] == args.paper]
    if args.year:
        results = [r for r in results if r['year'] == args.year]
    if args.query:
        q_lower = args.query.lower()
        results = [r for r in results if q_lower in r['qp_content'].lower() or q_lower in r['ms_content'].lower()]

    print(f"\n🔍 Found {len(results)} matching exam set(s):")
    for r in results:
        print(f"• [{r['syllabus_code']}] - {r['paper_name']} ({r['season_name']} {r['year']})")
        print(f"  📄 Markdown: {r['md_by_year_path']}")
        print(f"  📥 PDF QP:   {r['qp_pdf']}")
        print(f"  🎯 PDF MS:   {r['ms_pdf']}")
        if args.query:
            # show snippet
            pos = r['qp_content'].lower().find(args.query.lower())
            if pos != -1:
                snippet = r['qp_content'][max(0, pos-40):min(len(r['qp_content']), pos+120)].replace('\n', ' ')
                print(f"  🔎 QP snippet: \"...{snippet}...\"")
        print("-" * 60)

if __name__ == '__main__':
    main()
