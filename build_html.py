import csv
import json

with open("translations.json", encoding="utf-8") as f:
    translations = json.load(f)

with open("categories.json", encoding="utf-8") as f:
    categories = json.load(f)

rows = []
all_categories = set()

with open("words.csv", encoding="utf-8") as f:

    reader = csv.DictReader(f)

    for row in reader:

        category = categories.get(
            row["word"],
            "其它"
        )

        all_categories.add(category)

        rows.append(row)

html = f"""
<!DOCTYPE html>
<html lang="ja">

<head>

<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>日文常用語字典</title>

<style>

body{{
font-family:-apple-system,BlinkMacSystemFont,sans-serif;
margin:20px;
background:#f5f5f5;
}}

h1{{
text-align:center;
}}

#search{{
width:100%;
padding:10px;
font-size:16px;
margin-bottom:15px;
}}

.filters{{
margin-bottom:15px;
}}

.filters button{{
margin:4px;
padding:6px 12px;
cursor:pointer;
}}

table{{
width:100%;
border-collapse:collapse;
background:white;
}}

th{{
background:#222;
color:white;
}}

td,th{{
border:1px solid #ddd;
padding:10px;
vertical-align:top;
}}

.id{{
width:60px;
}}

.jp{{
font-size:20px;
font-weight:600;
}}

.romaji{{
font-size:12px;
color:#666;
margin-top:2px;
}}

.meaning{{
font-size:13px;
color:#888;
margin-top:2px;
}}

.sentence-jp{{
margin-top:2px;
}}

.sentence-zh{{
font-size:13px;
color:#666;
margin-top:4px;
}}

.audio{{
cursor:pointer;
background:none;
border:none;
font-size:16px;
padding:0;
margin-right:4px;
}}

</style>

</head>

<body>

<h1>日文常用語字典</h1>

<input
id="search"
placeholder="搜尋..."
onkeyup="filterRows()">

<div class="filters">

<button onclick="setCategory('全部')">
全部
</button>
"""

for cat in sorted(all_categories):

    html += f"""

<button onclick="setCategory('{cat}')">
{cat}
</button>

"""

html += """

</div>

<table id="dictionary">

<tr>

<th>ID</th>
<th>日文</th>
<th>例句</th>

</tr>

"""

for row in rows:

    idx = row["id"]

    word = row["word"]

    romaji = row["romaji"]

    meaning = row["meaning"]

    sentence = row["sentence"]

    category = categories.get(
        word,
        "其它"
    )

    sentence_zh = translations.get(
        sentence,
        ""
    )

    html += f"""

<tr data-category="{category}">

<td class="id">
{idx}
</td>

<td>

<div class="jp">

<button
class="audio"
onclick="
new Audio(
'audio/word/{idx}_{word}.m4a'
).play()
">
▶
</button>

{word}

</div>

<div class="romaji">
{romaji}
</div>

<div class="meaning">
{meaning}
</div>

</td>

<td>

<div class="sentence-jp">

<button
class="audio"
onclick="
new Audio(
'audio/sentence/{idx}_{word}.m4a'
).play()
">
▶
</button>

{sentence}

</div>

<div class="sentence-zh">
{sentence_zh}
</div>

</td>

</tr>

"""

html += """

</table>

<script>

let currentCategory = "全部";

function setCategory(cat){

currentCategory = cat;

filterRows();

}

function filterRows(){

let q =
document
.getElementById("search")
.value
.toLowerCase();

let rows =
document
.querySelectorAll(
"#dictionary tr[data-category]"
);

rows.forEach(row => {

let category =
row.dataset.category;

let categoryMatch =

currentCategory === "全部"

||

category === currentCategory;

let searchMatch =

row.innerText
.toLowerCase()
.includes(q);

row.style.display =

(categoryMatch && searchMatch)

? ""

: "none";

});

}

</script>

</body>
</html>
"""

with open(
    "index.html",
    "w",
    encoding="utf-8"
) as f:

    f.write(html)

print("index.html generated")