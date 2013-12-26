import MySQLdb as mdb
import os, os.path
import re

def work(rows):
	for row in rows:
		slug, content = row['slug'], row['content']
		name = rename(slug)
		dirname = os.path.dirname(name)

		if not os.path.isdir(dirname) and dirname != "":
			os.system("mkdir -p " + dirname)
		with open(name, 'w') as file:
			file.write(content)

def convert_to_md():
	md_links()
	md_headers()

def md_headers():
	pre = "find . -iname '*.md' | xargs sed -i "
	commands = [
		r' *=* *$/', # end of
		r'^====/####',
		r'^===/###',
		r'^==/##',
		r'^=/#',
		r'\*\s*/\* ',
		r'\s*\]\]/ \]\]',
	]
	for cmd in commands:
		c = pre + "'s/" + cmd + "/g'"
		os.system(c)

def md_links():
	files = md_get_files()
	for file_path in files:
		lines = []
		with open(file_path, 'r') as file:
			lines = file.readlines()
		new_links = md_link(lines)
		if new_links:
			with open(file_path, 'w') as file:
				file.writelines(new_links)

def md_link(lines):
	new_lines = []
	for line in lines:
		prog = re.compile(r"^(.*)\[\[\s*(.*)\s*\|\s*(.*)\s*\]\](.*)$")
		res = "".join(prog.sub(r"\1 [[ \3 | \2 ]] \4", line)).rstrip() + "\n"
		new_lines.append(res)
	return new_lines


def md_get_files():
	md_files = []
	for root, dirs, files in os.walk('.'):
		for file in files:
			if file.endswith('.md'):
				file_path = os.path.join(root, file)
				md_files.append(file_path)
	return md_files

def rename(slug):
	a = slug.split("/")[:-1]
	if a == ['']:
		a = ['Home']
	name = "/".join(a) + ".md"
	return name


def run():
	try:
		con = mdb.connect('localhost', 'root', 'manuel')
		cur = con.cursor(mdb.cursors.DictCursor)

		sql = "SELECT * FROM phabricator_phriction.phriction_content order by dateModified asc"
		cur.execute(sql)

		rows = cur.fetchall()
		work(rows)

	except mdb.Error, e:
		print(e.args)

def delete():
	os.system("find . -iname '*.md' -delete")

delete()
run()
convert_to_md()

