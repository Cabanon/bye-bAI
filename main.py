import yaml

with open("full.toml", "rb") as f:
    data = yaml.safe_load(f)

ublock_rules = []
for domain, rules in data.items():
    ublock_rule = f"{domain}##{','.join(rules)}"
    ublock_rules.append(ublock_rule)

with open("ublock.txt", "w") as f:
    f.write("\n".join(ublock_rules))
