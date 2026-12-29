
from pathlib import Path

folder = Path("/storage/emulated/0/Download/PS4-HOST")
folder.mkdir(parents=True, exist_ok=True)

html = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#101010">
<title>PS4 HOST</title>

<style>
* {box-sizing:border-box}

body {
    margin:0;
    background:#111;
    color:white;
    font-family:Arial,sans-serif;
    text-align:center;
}

header {
    background:#191919;
    padding:25px 10px;
    border-bottom:2px solid #2586ff;
}

h1 {
    margin:0;
    color:#fff;
    font-size:30px;
}

h2 {
    font-size:23px;
    margin:20px 0;
}

.container {
    width:95%;
    max-width:650px;
    margin:25px auto;
}

.buttons {
    display:grid;
    grid-template-columns:1fr 1fr;
    gap:12px;
}

a.btn {
    display:block;
    text-decoration:none;
    background:#303030;
    border:1px solid #555;
    border-radius:7px;
    color:white;
    padding:17px 7px;
    font-size:15px;
    font-weight:bold;
    transition:.2s;
}

a.btn:hover {
    background:#176fc5;
    border-color:#399aff;
}

.gold {
    background:#795b16 !important;
}

.restore {
    background:#a52626 !important;
    grid-column:1 / -1;
}

.status {
    background:#202020;
    padding:14px;
    margin-top:20px;
    border-radius:7px;
    color:#aaa;
}

footer {
    padding:25px 10px;
    color:#888;
    font-size:13px;
}

@media(max-width:350px) {
    .buttons {grid-template-columns:1fr}
}
</style>
</head>

<body>

<header>
<h1>PS4 HOST</h1>
<p>PS4 EXPLOIT HOST</p>
</header>

<div class="container">

<h2>Select Your Firmware</h2>

<div class="buttons">

<a class="btn gold"
href="https://gamerhack.github.io/g2all/">
GoldHEN Multi FW
</a>

<a class="btn"
href="https://gamerhack.github.io/505/">
5.05 FW v2.5
</a>

<a class="btn"
href="https://gamerhack.github.io/672goldhen/">
6.72 FW GoldHEN
</a>

<a class="btn"
href="https://gamerhack.github.io/672/">
6.72 FW v3.0
</a>

<a class="btn"
href="https://gamerhack.github.io/900goldhen/">
9.00 FW GoldHEN
</a>

<a class="btn"
href="https://gamerhack.github.io/900v3/">
9.00 FW v3.0
</a>

<a class="btn restore"
href="https://gamerhack.github.io/restore/">
Restore Host
</a>

</div>

<div class="status">
Welcome to PS4 HOST
</div>

</div>

<footer>
<p>PS4 HOST - Created with Python</p>
<p>Original exploit resources by GamerHack</p>
<p>© 2026</p>
</footer>

</body>
</html>
'''

file = folder / "index.html"
file.write_text(html, encoding="utf-8")

print("=" * 35)
print("PS4 HOST CREATED SUCCESSFULLY!")
print("=" * 35)
print("File location:")
print(file)
print("Upload index.html to GitHub Pages")
