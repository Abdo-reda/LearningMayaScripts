import argparse
import re
import os
import shutil

def main(): 
	parser = argparse.ArgumentParser(
		description="This is a batch renamer",
		usage="To replace all files"
	)
	
	parser.add_argument('inString', help="The word to replace")
	parser.add_argument('outString', help="The word to replace it with")

	parser.add_argument('-d', '--duplicate', help="Whether to duplicate or to replace", action='store_true')
	parser.add_argument('-r', '--regex', help="Whether to the patterns are regex", action='store_true')
	parser.add_argument('-o', '--out', help="The output location, default is current active directory")

	args = parser.parse_args()
	rename(
		args.inString, 
		args.outString, 
		duplicate=args.duplicate, 
		out_directory=args.out, 
		regex=args.regex
	)


def rename(in_string, out_string, duplicate=False, in_directory=None, out_directory=None, regex=False):
	if not in_directory:
		in_directory = os.getcwd()
	
	if not out_directory:
		out_directory = in_directory

	out_directory = os.path.abspath(out_directory)
	if not os.path.exists(out_directory):
		raise IOError(f"{out_directory} does not exist")
	
	in_directory = os.path.abspath(in_directory)
	if not os.path.exists(in_directory):
		raise IOError(f"{in_directory} does not exist")

	for cur_file_name in os.listdir(in_directory):
		if cur_file_name.startswith('.'): continue

		if regex:
			new_name = re.sub(in_string, out_string, cur_file_name)
		else:
			new_name = cur_file_name.replace(in_string, out_string)

		if new_name == cur_file_name: continue
		src_file = os.path.join(in_directory, cur_file_name)
		dest_file = os.path.join(out_directory, new_name)

		if duplicate:
			shutil.copy2(src_file, dest_file)
		else:
			os.rename(src_file, dest_file)


if __name__ == '__main__':
	main()