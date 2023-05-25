rm -rf ./clangData

python scripts/modifyFunctionNames.py && python scripts/modifyFunctionRunNums.py

./scripts/copyRandomFiles.sh 7812

./scripts/replaceHeader.sh data

python createDataset.py -i data -o clangData -p all

./scripts/changeNames.sh

mv data/* clangData/