
def split_csv_line(line):
    """Split a CSV line into fields, handling quoted fields with commas.
    Minimal but robust for well-formed CSV using double quotes.
    """
    fields = []
    cur = []
    in_quotes = False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == '"':
            # toggle in_quotes unless this is an escaped quote
            if in_quotes and i + 1 < len(line) and line[i + 1] == '"':
                cur.append('"')
                i += 1
            else:
                in_quotes = not in_quotes
        elif ch == ',' and not in_quotes:
            fields.append(''.join(cur))
            cur = []
        else:
            cur.append(ch)
        i += 1
    # append last field (strip trailing newline)
    if cur:
        fields.append(''.join(cur).rstrip('\n').rstrip('\r'))
    return fields


def unique_draft_teams(csv_path):
    """Return a tuple of unique `draft_team` values from the CSV.
    Order is preserved by first appearance. Raises ValueError if column
    `draft_team` is not found (case-insensitive search performed).
    """
    teams = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        header_line = f.readline()
        if not header_line:
            return tuple()
        headers = [h.strip() for h in split_csv_line(header_line)]
        # try exact header name first, then case-insensitive
        try:
            idx = headers.index('draft_team')
        except ValueError:
            low = [h.lower() for h in headers]
            if 'draft_team' in low:
                idx = low.index('draft_team')
            else:
                raise ValueError("Column 'draft_team' not found in CSV headers")

        for line in f:
            if not line.strip():
                continue
            cols = split_csv_line(line)
            if idx >= len(cols):
                continue
            team = cols[idx].strip()
            # strip surrounding quotes if present
            if len(team) >= 2 and team[0] == '"' and team[-1] == '"':
                team = team[1:-1]
            if team not in teams:
                teams.append(team)
    return tuple(teams)


if __name__ == '__main__':
    default = 'basketball.csv'
    
    path = input(f"Enter path to CSV [default: {default}]: ").strip()
    if not path:
        path = default
    try:
        teams = unique_draft_teams(path)
    except Exception as e:
        print("Error:", e)
    else:
        print(teams)
