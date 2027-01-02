---
title: "ソフトウェア"
source_title: "ソフトウェア"
source_url: "https://www.bi.cs.titech.ac.jp/~ohue/index.php?%A5%BD%A5%D5%A5%C8%A5%A6%A5%A7%A5%A2"
locale: "ja"
toc: true
home: false
---

<a id="content_1_0"></a><a id="k82a33b1"></a>
<a id="content_1_1"></a>

### MEGADOCK <a id="ma24bc54"></a>

[![MEGADOCK](/assets/fa2b1e79606c.png)](https://github.com/akiyamalab/MEGADOCK)

MEGADOCKは、2つのタンパク質の立体構造から結合の向きと位置を予測するソフトウェアです。多数のタンパク質の組み合わせを調べ、相互作用する候補を絞り込む研究にも利用できます。

[4.2.0](https://github.com/akiyamalab/MEGADOCK/releases/tag/4.2.0)ではCPU版とGPU版に独自の高速フーリエ変換（FFT）を実装しました。PDB形式に加え、圧縮していないPDBx/mmCIF形式のファイルを読み込めます。

- [Google Colabで試す](https://colab.research.google.com/github/ohuelab/MEGADOCK-on-Colab/blob/main/MEGADOCK_on_Colab.ipynb)
- [ソースコードと日本語の説明](https://github.com/akiyamalab/MEGADOCK/blob/master/README_ja.md)
- [ビルドガイド](https://github.com/akiyamalab/MEGADOCK/blob/master/doc/BUILD_ja.md)・[コマンドの使い方](https://github.com/akiyamalab/MEGADOCK/blob/master/doc/README_ja.md)
- [Dockerイメージ（CPU版・GPU版）](https://hub.docker.com/r/tonets/megadock)
- [関連論文（Bioinformatics, 2014）](https://doi.org/10.1093/bioinformatics/btu532)・[関連する研究内容](/research/#hcb43714)

### 過去の配布版

- [「京」コンピュータ向けMPI/OpenMPハイブリッド並列版（理研）](http://www.islim.org/islim-dl_j.html)
