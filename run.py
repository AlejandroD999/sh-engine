from engine import SearchEngine
from data.links import extract_links

"""
parser = setup_parser()
parsed = parse(parser)

shen = SearchEngine(parsed.query)
"""
# engine = SearchEngine("humans")

links = extract_links("""A '''volcano''' is an opening in a planet's crust where [[magma]] and gas escape.
Most form near the boundaries of [[tectonic plates]]. See also [[Volcanoes]],
[[Mount Fuji|Fuji]], and [[Basalt#Formation|basaltic lava]].

== Types ==
* [[Shield volcano|Shield volcanoes]] have gentle slopes.
* [[stratovolcano]]es are steep and explosive.
* A [[Caldera]] forms when a [[magma chamber]] collapses.

{{Infobox geology|type=landform}}
Eruptions can produce [[Lava]], [[ash]], and [[pyroclastic flow]]s.&lt;ref&gt;Example source&lt;/ref&gt;

[[File:Eruption.jpg|thumb|An eruption]]
[[Category:Volcanology]]
[[Nonexistent volcano page]]""")

for link in links:
    print(link)
