import MySQLdb as mdb
import os, os.path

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
	pre = "find . -iname '*.md' | xargs sed -i "
	commands = [
		' *=* *$/', # end of
		'^=/#',
		'^==/##',
		'^===/###',
		'^====/####',
		' \[\[(.*)\|(.*)\]\]/\[\[\2\|\1\]\]'
	]
	for cmd in commands:
		c = pre + "'s/" + cmd + "/g'"
		os.system(c)

	# for root, dirs, files in os.walk('.'):
	# 	for file in files:
	# 		if not file.endswith('.md'):
	# 			continue
	# 		path = os.path.join(root, file)
	# 		print(path)

	# 		with open(path, 'rw') as file:
	# 			content = file.readlines()
	# 			for i, line in enumerate(content):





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