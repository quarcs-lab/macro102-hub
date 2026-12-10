#!/bin/bash
# gen.sh NAME : generates drafts/NAME.png from the prompts.md section "## NAME"
cd "$(dirname "$0")"
NAME=$1
STYLE=$(awk '/^STYLE = /{f=1;sub(/^STYLE = /,"")} f&&/^$/{exit} f' prompts.md)
BODY=$(awk -v h="## $NAME " 'index($0,h)==1{f=1;next} /^## /{f=0} f' prompts.md)
codex exec --skip-git-repo-check -C "$PWD/drafts" --sandbox workspace-write "Use your image generation tool to create this image.

$STYLE

Subject: $BODY

After generating the image, copy the PNG into the current working directory as $NAME.png. Do not create any other file. Reply with the file path and its pixel dimensions." < /dev/null > "drafts/$NAME.log" 2>&1
ls -la "drafts/$NAME.png" 2>&1 | tail -1
