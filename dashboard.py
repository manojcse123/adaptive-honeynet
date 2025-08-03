import json
import streamlit as st
from collections import defaultdict

log_path = "cowrie/var/log/cowrie/cowrie.json"
attackers = defaultdict(list)

with open(log_path) as f:
    for line in f:
        try:
            log = json.loads(line)
            ip = log.get("src_ip")
            if ip and log["eventid"] == "cowrie.command.input":
                attackers[ip].append(log["input"])
        except:
            continue

st.title("👨‍💻 Attacker Behavior Dashboard")

for ip, cmds in attackers.items():
    st.subheader(f"🔍 Attacker IP: {ip}")
    for cmd in cmds:
        st.text(f"➤ {cmd}")
