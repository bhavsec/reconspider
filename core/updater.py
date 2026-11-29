import re
import subprocess
import sys
from requests import get

from .update_log import changes
from .colors import run, que, good, bad, info, end, green


def update():
    print('\n%s Checking for updates..' % run)
    try:
        latestCommit = get(
            'https://raw.githubusercontent.com/bhavsec/reconspider/master/core/update_log.py',
            timeout=15,
        ).text
    except Exception as e:
        print('\n%s Failed to check for updates: %s' % (bad, e))
        return

    if changes not in latestCommit:
        match = re.search(r"changes = '''(.*?)'''", latestCommit)
        changelog = match.group(1).split(';') if match else ['Upstream updates available']
        print('\n%s A new version of ReconSpider is available.' % good)
        print('\n%s Changes:' % info)
        for change in changelog:
            print('%s>%s %s' % (green, end, change))

        choice = input('\n%s Would you like to update? [Y/n] ' % que).strip().lower()
        if choice == 'y':
            print('\n%s Updating ReconSpider..' % run)
            res = subprocess.run(['git', 'pull', '--ff-only'], check=False)
            if res.returncode == 0:
                print('\n%s Update successful!' % good)
                sys.exit(0)
            else:
                print('\n%s Update failed. Please run `git pull` manually.' % bad)
        else:
            print('\n%s Update Canceled!' % bad)
    else:
        print('\n%s ReconSpider is up to date!' % good)
