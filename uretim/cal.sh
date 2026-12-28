#!/bin/bash
cd /root/fab; for a in "$@"; do python3 m/$a.py 2>&1 | grep -v "^Fra\|Saved\|cycles \|^$\|INFO\|^Info" ; done
