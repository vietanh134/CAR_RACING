
def gen_level_1():
    rows = ["#" * 40]
    # S at 1-9
    rows.append("#S........##############################")
    rows.append("#S........##############################")
    # Path overlaps at 8-9
    rows.append("########..........######################")
    rows.append("########..........######################")
    # Path overlaps at 16-17
    rows.append("########..................##############")
    rows.append("########..................##############")
    # Path overlaps at 24-25
    rows.append("########################..........######")
    rows.append("########################..........######")
    # Path overlaps at 32-33
    rows.append("########################................")
    rows.append("########################................")
    # Path overlaps at 32-33
    rows.append("##################################....##")
    rows.append("##################################....##")
    # Path overlaps at 34-35
    rows.append("#####...............................####")
    rows.append("#####...............................####")
    # Path overlaps at 6-7
    rows.append("#####..#################################")
    rows.append("#####..#################################")
    # Path overlaps at 6-7
    rows.append("#......................................#")
    rows.append("#......................................#")
    # Path overlaps at 37-38
    rows.append("#####################################..#")
    rows.append("#####################################..#")
    # Final stretch to F
    rows.append("######################################.F")
    rows.append("######################################.F")
    rows.append("######################################.F")
    rows.append("######################################.F")
    # Fill remaining rows to 30
    while len(rows) < 29:
        rows.append("#" * 40)
    rows.append("#" * 40)
    
    final_rows = []
    for r in rows[:30]:
        r = r.ljust(40, "#")[:40]
        final_rows.append(r)
    return "\n".join(final_rows)

print(gen_level_1())

print(gen_level_1())
