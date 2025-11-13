dir=$1
cd "$dir"
for var in *;
do
    python3 bf.py -i "$dir/$var" -t 300
done