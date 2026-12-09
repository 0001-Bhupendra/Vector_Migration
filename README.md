# Vector_Migration
All the files related to Vecto Migration for BEG_BCM Project

## Repository checks

The **Check all files** workflow runs on every push and pull request. It checks
all tracked text files, including unchanged files, for whitespace errors and
merge conflict markers using Git. Binary files are not checked.

Run the same check locally after committing your changes:

```sh
git diff --check "$(git hash-object -t tree /dev/null)" HEAD
```
