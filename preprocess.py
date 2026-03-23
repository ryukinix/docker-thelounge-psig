import re
from datetime import datetime

def convert_irc_log(input_file, output_file):
    # Regex to capture the timestamp, the prefix (like <user> or ***), and the message
    # Group 1: ISO Timestamp, Group 2: Prefix/User, Group 3: Message content
    log_pattern = re.compile(r"\[(.*?)\]\s+(\S+)\s+(.*)")

    try:
        with open(input_file, 'r') as infile, \
             open(output_file, 'w') as outfile:

            for line in infile:
                match = log_pattern.match(line.strip())
                if not match:
                    continue

                raw_ts, prefix, content = match.groups()

                # 1. Reformat Timestamp
                # Strip the 'Z' and microseconds for easier parsing
                clean_ts = raw_ts.split('.')[0].replace('T', ' ')
                dt = datetime.strptime(clean_ts, '%Y-%m-%d %H:%M:%S')
                new_ts = dt.strftime('%Y/%m/%d %H:%M:%S')

                # 2. Handle System Messages (***) vs User Messages (<user>)
                if prefix == "***":
                    # Check if it's a quit/join/part
                    # rbot usually formats these as "@ Quit: user: reason"
                    parts = content.split(' ')
                    user = parts[0]
                    action = parts[1] # quit, join, etc.
                    reason = " ".join(parts[2:])

                    # Formatting as a generic rbot system notice
                    formatted_line = f"[{new_ts}] @ {action.capitalize()}: {user}: {reason}\n"
                else:
                    # Standard message: [ts] <user> message
                    prefix = prefix.replace("<@", "<")
                    formatted_line = f"[{new_ts}] {prefix} {content}\n"

                outfile.write(formatted_line)

        print(f"Success! Reformatted logs saved to: {output_file}")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    # Change these filenames as needed
    import sys
    input_fpath = sys.argv[1]
    output_fpath = input_fpath.replace(".log", ".output.log")
    convert_irc_log(input_fpath, output_fpath)
