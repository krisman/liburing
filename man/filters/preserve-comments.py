#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-2.0-or-later

import sys
import re

def preserve_groff_comments(source_text):
    lines = source_text.splitlines()
    processed_lines = []
    for line in lines:
        if line.strip().startswith('.\\\"'):
            processed_lines.append("{}".format(line))
    return "\n".join(processed_lines)+"\n"

if __name__ == "__main__":
    input_text = sys.stdin.read()
    output_text = preserve_groff_comments(input_text)
    sys.stdout.write(output_text)
