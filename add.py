import MySQLdb as mdb
import os, os.path
import re

class LineParser:

	def __init__(self):
		md_files = []
		for root, dirs, files in os.walk('.'):
			for file in files:
				if file.endswith('.md'):
					file_path = os.path.join(root, file)
					md_files.append(file_path)
		self.files = md_files
		self.funs = []

	def add_fun(self, fun):
		self.funs.append(fun)

	def run(self):
		for file_path in self.files:
			lines = []
			new_lines = []
			with open(file_path, 'r') as file:
				lines = file.readlines()
			for line in lines:
				new = line
				for fun in self.funs:
					new = fun(new)
				new_lines.append(new)
			with open(file_path, 'w') as file:
				file.writelines(new_lines)
			if not new_lines:
				print("Sletter", file_path)
				os.remove(file_path)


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
	lp = LineParser()
	md_links(lp)
	md_headers(lp)
	md_code(lp)
	lp.run()

def md_headers(lp):
	prog = re.compile(r"^=*$")
	def fun(line):
		strip = line.strip()
		if strip.startswith("=") and not prog.match(strip):
			while strip.endswith("="):
				strip = strip[:-1]
			return strip.strip().replace("=", "#")
		else:
			return line
	lp.add_fun(fun)

def md_links(lp):
	prog = re.compile(r"^(.*)\[\[\s*(.*)\s*\|\s*(.*)\s*\]\](.*)$")
	def fun(line):
		return "".join(prog.sub(r"\1 [[ \3 | \2 ]] \4", line)).rstrip() + "\n"
	lp.add_fun(fun)

def md_code(lp):
	def fun(line):
		if line.startswith("  "):
			return "  " + line
		return line
	lp.add_fun(fun)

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

