def build_baggage_map(flight_manifest):
    return {bag['tag_id']: bag['passenger_name'] for bag in flight_manifest}
def reconcile_bags(bag_map, scanned_tags):
    manifest_bags = set(bag_map)
    scanned_bags = set(scanned_tags)
    lost_bags = manifest_bags - scanned_bags
    mystery_bags = scanned_bags - manifest_bags
    return lost_bags, mystery_bags
def generate_lost_report(bag_map, lost_tag_set):
    report = [ f"MISSING: Bag {tag} (Owner: {bag_map[tag]})"
        for tag in lost_tag_set
]
    report.sort(key=lambda line: line.split("Owner: ")[1])
    return report
manifest = [
    {'tag_id': "BAG-001", 'passenger_name': "Wei Chen"},
    {'tag_id': "BAG-002", 'passenger_name': "Anita Roy"},
    {'tag_id': "BAG-003", 'passenger_name': "Leo Das"}
]

scanned = ["BAG-001", "BAG-003", "BAG-999"]
bag_map = build_baggage_map(manifest)
lost, mystery = reconcile_bags(bag_map, scanned)
report = generate_lost_report(bag_map, lost)

print("Lost Bags:", lost)
print("Mystery Bags:", mystery)
print("Report:", report)