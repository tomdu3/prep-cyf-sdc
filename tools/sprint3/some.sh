#/bin/bash

# 1. What was the name of the first person to play the game?
cat game.json | jq ' .[0].name'

# 2. What was the name of the last person to play the game?
cat game.json | jq -r ' .[-1].name'

# 3. Who had the highest score?
# cat game.json | jq ' .[].score' | sort -nr | head -n 1
jq -r 'max_by(.score).name' game.json

# 4. The names of everyone who played the game directly after Daniel?
jq -r '[range(length - 1) as $i | select(.[$i].name == "Daniel") | .[$i + 1].name] | .[]' game.json
