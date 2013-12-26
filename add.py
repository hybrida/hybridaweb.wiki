import MySQLdb as mdb
from pprint import pprint
import collections
import os, os.path

def work(rows):
	all = {}

	for row in rows:
		slug, content = row['slug'], row['content']
		name = rename(slug)
		dirname = os.path.dirname(name)

		if not os.path.isdir(dirname) and dirname != "":
			os.system("mkdir -p " + dirname)
		with open(name, 'w') as file:
			file.write(content)

def convert_to_md():
	pre = "find . -iname '*.md' | xargs sed -i "
	commands = [
		' *=* *$/', # end of
		'^=/#',
		'^==/##',
		'^===/###',
		'^====/####',
	]
	for cmd in commands:
		c = pre + "'s/" + cmd + "/g'"
		os.system(c)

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

run()
convert_to_md()