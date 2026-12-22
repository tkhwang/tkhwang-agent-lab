# [manning] ai agents and applications


## Chapter03

![fig](./fig/fig3.1.png)

### 예제 문서 준비

`03-summarization_examples.ipynb`의 "Summarizing across documents" 예제는 `ch03/Paestum/`에 있는 문서 3개를 읽는다. 저작권이 있는 자료라 이 저장소에는 포함하지 않으므로, [책의 예제 저장소](https://github.com/roberto-inf/building-llm-applications/tree/main/ch03/Paestum)에서 받는다. `ch03` 폴더에서 실행한다:

```bash
mkdir -p Paestum
for f in Paestum-Britannica.docx PaestumRevisited.pdf Paestum-Encyclopedia.txt; do
  curl -fsSL "https://raw.githubusercontent.com/roberto-inf/building-llm-applications/main/ch03/Paestum/$f" -o "Paestum/$f"
done
```
