import pandas as pd


def get_active_bits(alarm_word):
    active_bits = []

    for bit in range(32):
        if alarm_word & (1 << bit):  #shift left 1 and anding it with the alarm word.
            active_bits.append(bit)

    return active_bits


def get_first_alarm_bit(alarm_word):
    active_bits = get_active_bits(alarm_word)

    if len(active_bits) == 0:
        return None

    return active_bits[0] #first alarm only, as usually it's a mechanical system and the PLC scan cycle is around


stops_df = pd.read_csv("data/machine_stops.csv")
mapping_df = pd.read_csv("data/alram_mapping.csv")

stops_df["active_bits"] = stops_df["alarm_word_dint"].apply(get_active_bits)
stops_df["first_alarm_bit"] = stops_df["alarm_word_dint"].apply(get_first_alarm_bit)

result_df = stops_df.merge(
    mapping_df,
    left_on="first_alarm_bit",
    right_on="bit",
    how="left"
)

result_df.to_csv("data/first_alarm_results.csv",index=False)

print(result_df[
    [
        "timestamp",
        "machine",
        "alarm_word_dint",
        "active_bits",
        "first_alarm_bit",
        "alarm_tag",
        "alarm_description",
        "priority"
    ]
])

print(result_df["alarm_tag"].value_counts() )