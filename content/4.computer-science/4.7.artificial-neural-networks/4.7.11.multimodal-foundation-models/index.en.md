---
title: Multimodal Foundation Models
description: Why models need several modalities and the four design questions (representation, alignment, interaction, objective); tokenizing images, audio and video; contrastive image–text pre-training (CLIP, SigLIP) and zero-shot transfer; the connector paradigm (BLIP-2's Q-Former, LLaVA's projector, Qwen-VL's resampler, dynamic resolution and M-RoPE in Qwen2-VL); native early-fusion models (Chameleon, Emu3) and why generation differs from understanding; audio with neural codecs and residual vector quantization, Whisper, AudioLM, AudioPaLM, AudioGen, audio LLMs and full-duplex dialogue (Moshi); video tokens, long-video memory, VideoPoet and video diffusion, latent prediction with V-JEPA 2; world models (Genie) and vision–language–action models (PaLM-E, RT-2); data mixtures, evaluation and architectural trade-offs.
---

The **language models** of the previous chapters read and write text. People and robots, however, act in a world that reaches them through several channels at once: vision carries objects, space, written text and affordances; audio carries words together with prosody, emotion and non-speech events; video adds time, motion and causality. A multimodal foundation model connects such signals with language, with actions or with generated media, so that it can perceive, reason and act or create. This chapter follows the development of these models from 2021 to 2026 along four questions: what the unit of computation of each modality is, how modalities come to share meaning, where they interact inside the network, and what the model is trained to predict. It starts with the **vision Transformer** ([4.7.6](/4.7.6#sec-6.9)) and contrastive image–text training (CLIP), continues with the "connector" models that attach a vision encoder to a pre-trained language model (BLIP-2, LLaVA, Qwen-VL) and the native models that put all modalities into one token sequence (Chameleon, Emu3), and then turns to audio, video, world models and robots. It ends with data, evaluation and the trade-offs between architectures. The models build on **pre-training** and **instruction tuning** ([4.7.7](/4.7.7)) and on the large language models of [4.7.9](/4.7.9); image and video generation by diffusion is the subject of [4.7.10](/4.7.10) and is used here without being re-derived. This is the last chapter of the course.

## 11.1. Motivation and Design Questions

### 11.1.1. Why Multimodality

Each modality observes only part of a situation. A photograph shows a scene but not what was said in it; a transcript records the words but not the tone or the gesture that disambiguates them; a single frame cannot tell whether a glass is falling or being put down. A multimodal model therefore has to infer a task-relevant state from heterogeneous evidence:

```mermaid
flowchart LR
    I["inputs: image, speech, audio, video, sensors"] --> R["representation: continuous features or discrete tokens"]
    R --> C["cross-modal reasoning: alignment, memory, grounding"]
    C --> O["outputs: text, image, audio, actions"]
```

Two engineering questions run through the whole chapter: how to share computation (one network for everything, or specialized parts joined by an interface), and how to preserve the structure that is specific to each modality (the two-dimensional layout of an image, the time axis of audio and video) when everything is turned into sequences.

### 11.1.2. A Short History

| Period | Stage | Representative models | What changed |
|---|---|---|---|
| 2017–2020 | backbones | **Transformer** for text, then vision | one architecture can process any sequence of **tokens** |
| 2021–2022 | alignment | ViT, CLIP, Flamingo | reusable visual representations that share a space with language |
| 2023 | connectors | BLIP-2, LLaVA, Qwen-VL | a small learned interface turns a language model into a visual assistant |
| 2024 | native and streaming | Chameleon, Emu3, GPT-4o, Moshi, VideoPoet | one sequence model over all modalities; real-time speech |
| 2025–2026 | prediction and action | V-JEPA 2, Genie 3, vision–language–action models | models that predict controllable futures and output actions |

### 11.1.3. Four Design Questions

| Question | Possible answers |
|---|---|
| Representation: what is the unit of computation? | image patches, video frames or space-time patches, spectrogram frames, neural codec tokens, latent states |
| Alignment: how do modalities share semantics? | contrastive loss, linear or MLP projection, learned queries, resampling |
| Interaction: where does cross-modal attention happen? | early fusion in one sequence, a connector before the language model, **cross-attention** layers inside it, an external memory |
| Objective: what does the model optimize? | understanding (text output), generation (media output), control (actions), or all three |

The answers group the models into four families, which give the structure of this chapter:

| Family | Examples | Characteristics |
|---|---|---|
| dual encoder | CLIP, SigLIP | independent encoders for image and text, shared embedding space |
| connector-based multimodal LLM | BLIP-2, LLaVA, Qwen-VL | frozen or mostly frozen pre-trained modules joined by a small learned interface |
| native or unified model | Chameleon, Emu3 | interleaved tokens of all modalities, shared backbone and objective |
| predictive or embodied model | V-JEPA 2, Genie, PaLM-E, RT-2 | latent dynamics, actions, closed-loop interaction |

### 11.1.4. Every Modality Becomes a Sequence

A Transformer consumes a sequence of vectors, so each modality must be turned into one: a sequence, a latent grid that is flattened, or a stream of discrete units.

| Modality | Raw form | Usual units | Typical rate |
|---|---|---|---|
| text | string | subword tokens from **tokenization** ([4.7.5](/4.7.5)) | about $1.3$ tokens per English word |
| image | $H \times W \times 3$ array | patch embeddings (continuous) or codebook indices of a visual tokenizer (discrete) | $256$–$2000$ tokens per image |
| audio | waveform at $16$–$48\,\mathrm{kHz}$ | spectrogram frames, encoder features, or neural codec tokens | $12.5$–$75$ frames per second, several codebooks each |
| video | $T \times H \times W \times 3$ array | per-frame patches, or space-time patches of a video tokenizer | frames per second times tokens per frame |

For understanding, continuous features are enough: they only have to carry information to the model. For generation, the representation must also be predictable by the model and decodable back into pixels or sound, which is why generative systems use discrete tokens with a decoder, or continuous latents of an **autoencoder** that a diffusion model can produce ([4.7.10](/4.7.10)).

## 11.2. Alignment: ViT and CLIP

### 11.2.1. Images as Token Sequences

The **vision Transformer** (Definition 6.9.1) cuts an image of size $H \times W$ into patches of $P \times P$ pixels, embeds each patch linearly and processes the sequence of
$$
N = \frac{HW}{P^2}
$$
patch tokens with a standard Transformer encoder. Because ViT exposes vision as tokens, it became the image encoder of CLIP and, through CLIP, of most multimodal language models. Self-attention mixes information across all patches in every layer, so global context is available immediately, but its cost grows as $O(N^2)$, and the choice of $P$ and resolution is a trade-off:

| Choice | Effect on tokens | Gain | Cost |
|---|---|---|---|
| larger $P$ | fewer | lower compute | small text and small objects disappear (OCR, small-object recognition) |
| smaller $P$ | more | finer detail | attention cost and memory grow quadratically in $N$ |
| higher $H, W$ | more | more evidence | useful only if the data, objective and decoder exploit it |
| dynamic resolution | variable $N$ | cost adapted to the image, detail preserved where needed | variable-length batches (§11.3.4) |

A $336 \times 336$ image with $P = 14$ gives $24^2 = 576$ tokens; a $1344 \times 1344$ document page gives $9216$, already a long text. The left panel of the figure in §11.6.1 compares these budgets.

### 11.2.2. Contrastive Language–Image Pre-training

Supervised image classifiers learn a fixed set of labels. The web, however, contains hundreds of millions of images with free-text descriptions (alt texts, captions), a weak but enormously varied supervision. Radford et al. (2021) learned from it with **contrastive learning** ([7.16.48](/7.16.48#sec-48.5)): instead of predicting the exact caption, which is hard and wasteful, the model only has to recognize which caption belongs to which image.

**Definition 11.2.1 (Contrastive Language–Image Pre-training)** **Contrastive language–image pre-training** (CLIP) trains an image encoder $f$ and a text encoder $g$, each followed by a linear projection and $L_2$ normalization, on a minibatch of $N$ matched pairs $(x_i, t_i)$. With $\boldsymbol{u}_i = f(x_i)/\|f(x_i)\|$, $\boldsymbol{v}_j = g(t_j)/\|g(t_j)\|$ and the similarity logits $s_{ij} = \boldsymbol{u}_i^{\mathsf T}\boldsymbol{v}_j/\tau$, it minimizes the symmetric **cross-entropy**
$$
\ell = -\frac{1}{2N}\sum_{i=1}^N\left[\log\frac{\exp(s_{ii})}{\sum_{j=1}^N\exp(s_{ij})} + \log\frac{\exp(s_{ii})}{\sum_{j=1}^N\exp(s_{ji})}\right], \tag{11.1}
$$
where the **temperature** $\tau > 0$ is learned. The first term classifies, for each image, the correct caption among the $N$ captions of the batch; the second does the same for each caption.

The $N \times N$ similarity matrix has the matched pairs on its diagonal, and every other entry of a row or column serves as a negative example; each term of Eq. (11.1) is the InfoNCE loss of [Definition 48.5.1](/7.16.48#def-48.5.1). The original CLIP was trained on $400$ million image–text pairs with a batch size of $32\,768$, so each image is contrasted with $32\,767$ wrong captions; the image encoder was a ResNet or a ViT (the largest ViT-L/14 at $336$ pixels) and the text encoder a $12$-layer Transformer. The temperature is parametrized as $\tau = \exp(-\theta)$, initialized at $0.07$ and clipped so that $1/\tau \le 100$. In PyTorch:

```python
import torch
import torch.nn.functional as F


def clip_loss(img_feat, txt_feat, logit_scale):
    # img_feat, txt_feat: (N, d) projected encoder outputs of N matched pairs
    # logit_scale: learnable scalar, log(1 / tau), initialized at log(1 / 0.07)
    u = F.normalize(img_feat, dim=-1)
    v = F.normalize(txt_feat, dim=-1)
    logits = logit_scale.clamp(max=torch.log(torch.tensor(100.0))).exp() * u @ v.T
    targets = torch.arange(u.shape[0], device=u.device)
    loss_i2t = F.cross_entropy(logits, targets)    # each image chooses its caption
    loss_t2i = F.cross_entropy(logits.T, targets)  # each caption chooses its image
    return (loss_i2t + loss_t2i) / 2
```

The figure trains a miniature version: two linear encoders, applied to "images" and "captions" that are different noisy functions of a shared latent factor, learn to map matched pairs to nearby unit vectors.

![A miniature CLIP trained with Eq. (11.1) ($\tau = 0.1$, batch size 64, 400 steps of gradient descent on two linear encoders into an 8-dimensional embedding space). Left: the loss falls from about 10 (random encoders at a low temperature give confident wrong scores, above the value $\log 64$ of uniform scores) to about 0.7, while the top-1 image-to-caption retrieval accuracy on a held-out batch of 64 rises from chance (1/64) to about 0.9. Middle and right: cosine similarities of 16 held-out image–caption pairs before and after training; training concentrates the similarity on the diagonal of matched pairs.](./plots/contrastive-alignment.py)

### 11.2.3. Zero-Shot Transfer

**Definition 11.2.2 (Zero-Shot Transfer)** **Zero-shot transfer** is the application of a pre-trained model to a task whose classes or examples it was not trained on, without any task-specific training. For a CLIP model and classes $c = 1, \dots, C$, each class name is inserted into a prompt such as "a photo of a {class}.", encoded as $\boldsymbol{v}_c$, and an image with embedding $\boldsymbol{u}$ is assigned
$$
\hat c = \arg\max_c \boldsymbol{u}^{\mathsf T}\boldsymbol{v}_c, \qquad p(c \mid x) = \frac{\exp(\boldsymbol{u}^{\mathsf T}\boldsymbol{v}_c/\tau)}{\sum_{c'}\exp(\boldsymbol{u}^{\mathsf T}\boldsymbol{v}_{c'}/\tau)}.
$$

The classifier is defined by language rather than by a fixed output layer: the text embeddings $\boldsymbol{v}_c$ play the role of the weight vectors of a linear **softmax** classifier, and new categories are added by writing their names, without retraining the image encoder. The largest CLIP model reached $76.2\%$ zero-shot top-1 accuracy on ImageNet, the accuracy of a ResNet-50 trained on the $1.28$ million labeled ImageNet images, and was markedly more robust than supervised models on distribution shifts such as sketches and renditions of the same classes. Prompt engineering matters: "a photo of a {class}" works better than the bare class name, which can be ambiguous ("crane" the bird or the machine), and averaging the text embeddings of many prompt templates (prompt ensembling) adds a few points.

### 11.2.4. Limitations and Successors

| CLIP aligns well | CLIP remains limited in |
|---|---|
| global semantic similarity | fine-grained grounding: which region corresponds to which phrase |
| image–text retrieval | exact spatial relations, counting, attribute binding ("a red cube on a blue sphere" versus the reverse) |
| zero-shot category transfer | visual generation (it has no decoder) |
| classes defined by language | causal and temporal reasoning |

The limitations follow from the objective. A caption only has to be distinguished from the other captions of the batch, which rarely differ only in word order, so the text encoder can behave like a bag of words (Yuksekgonul et al. 2023); a single global vector per image cannot express where things are. CLIP also reads text in images so readily that a handwritten label "iPod" on an apple changes its prediction (a *typographic attack*). These gaps motivated the learned interface between visual features and a language model in §11.3.

The contrastive recipe itself has been refined. OpenCLIP reproduced CLIP on the public LAION datasets. SigLIP (Zhai et al. 2023) replaces the batch-wide softmax by an independent binary classification of every pair,
$$
\ell = -\frac{1}{N}\sum_{i=1}^N\sum_{j=1}^N\log\sigma\bigl(z_{ij}(t\,\boldsymbol{u}_i^{\mathsf T}\boldsymbol{v}_j + b)\bigr), \qquad z_{ij} = \begin{cases}1, & i = j,\\ -1, & i \ne j,\end{cases} \tag{11.2}
$$
with learnable scale $t$ and bias $b$ ($\sigma$ the logistic function). Without the normalization over the batch, the loss of each pair is computed locally, which simplifies distributed training and works well at smaller batch sizes; SigLIP and SigLIP 2 (2025) encoders are among the most common vision encoders of current open multimodal models. CLIP embeddings also serve generation: the text encoder of CLIP conditions Stable Diffusion, and DALL-E 2 (unCLIP, 2022) generates an image by first mapping a CLIP text embedding to a CLIP image embedding and then decoding it with a diffusion model ([4.7.10](/4.7.10)).

## 11.3. The Connector Paradigm

### 11.3.1. Architecture

Training a vision–language model from scratch is expensive, while strong vision encoders (CLIP, SigLIP) and strong language models are available. The connector paradigm reuses both and learns only what is missing.

**Definition 11.3.1 (Multimodal Large Language Model)** A **multimodal large language model** (MLLM) is a large language model that accepts inputs of other modalities in its context. In the connector design it consists of a pre-trained modality encoder (for images usually a CLIP or SigLIP ViT), a **connector** that maps the encoder outputs to a sequence of vectors in the embedding space of the language model, and the language model, which processes these vectors together with the text **token** embeddings and generates text.

```mermaid
flowchart LR
    I["image"] --> E["vision encoder (CLIP / SigLIP ViT)"]
    E --> C["connector: projector, query former or resampler"]
    C --> L["large language model"]
    T["text prompt"] --> L
    L --> O["text output"]
```

Three designs of the connector dominate, represented by BLIP-2 (learned queries, frozen modules), LLaVA (a simple projector) and Qwen-VL (a cross-attention resampler). A fourth, used by Flamingo (DeepMind, 2022) and by Llama 3.2 Vision (2024), does not put visual tokens into the input sequence at all but inserts gated **cross-attention** layers into the frozen language model, through which text tokens attend to the visual features; Flamingo's gates are initialized at zero, so that training starts from the unchanged language model.

### 11.3.2. BLIP-2 and the Q-Former

**Definition 11.3.2 (Q-Former)** The **Q-Former** (Querying Transformer; Li et al. 2023) is a small Transformer with a fixed set of $K$ learnable query embeddings. In each layer the queries attend to each other by self-attention and to the features of a frozen image encoder by cross-attention; the $K$ output vectors are projected linearly into the embedding space of a frozen language model.

BLIP-2 used $K = 32$ queries of dimension $768$, a Q-Former of $188$ million parameters initialized from BERT-base, the frozen EVA-CLIP ViT-g/14 and frozen OPT or Flan-T5 language models. The fixed $K$ controls the bandwidth into the language model and makes the interface independent of the image resolution, while cross-attention lets each query select evidence from the whole feature map. Training is bootstrapped in two stages:

1. Vision–language representation learning: with the image encoder frozen, the Q-Former is trained to align its queries with text by three objectives that share the same parameters but use different attention masks: image–text contrastive learning (as in CLIP, between query outputs and the text embedding), image–text matching (binary classification of matched and hard negative pairs) and image-grounded text generation.
2. Vision-to-language generation: the Q-Former output, after a linear layer, is prepended to the input of the frozen language model as soft visual prompts, and the model is trained on image-conditioned language generation, so that the language model learns to read the projected visual tokens as context.

With only the Q-Former and the projection trainable, BLIP-2 outperformed the $80$-billion-parameter Flamingo on zero-shot VQAv2 with $54$ times fewer trainable parameters. The fixed number of queries is also its weakness: $32$ vectors are an information bottleneck for documents, charts and small text.

### 11.3.3. LLaVA and Visual Instruction Tuning

**Definition 11.3.3 (Visual Instruction Tuning)** **Visual instruction tuning** (Liu et al. 2023) is the **instruction tuning** of a multimodal language model on (image, instruction, response) triples, so that it follows free-form instructions about images.

LLaVA made the connector deliberately simple: the patch features of a CLIP ViT-L/14 pass through a linear projection into the word-embedding space of the Vicuna language model, and the projected patches are placed in the prompt like word embeddings. The language model does the reasoning; the projector only learns the cross-modal interface. The key contribution was the data: lacking human-written visual instructions, the authors gave the text-only GPT-4 the captions and object bounding boxes of COCO images and asked it to write conversations, detailed descriptions and complex reasoning questions with answers, producing $158$ thousand instruction samples. Training has two stages:

1. Feature alignment: on $595$ thousand image–caption pairs, only the projection is trained (encoder and language model frozen).
2. End-to-end instruction tuning: the projection and the language model are trained on the instruction data, the vision encoder stays frozen.

LLaVA-1.5 (2023) replaced the linear layer by a two-layer MLP, raised the input resolution to $336$ pixels ($576$ visual tokens) and added academic VQA data with short-answer prompts; it reached the best results of its time on many benchmarks with about $1.2$ million training samples and one day of training on eight GPUs. LLaVA-NeXT (2024) handled higher resolutions by cutting the image into tiles that are encoded separately, plus a downscaled global view.

```python
import torch.nn as nn


class Projector(nn.Module):
    """LLaVA-1.5 connector: maps CLIP patch features to the LLM embedding space."""

    def __init__(self, d_vis=1024, d_llm=4096):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(d_vis, d_llm), nn.GELU(), nn.Linear(d_llm, d_llm))

    def forward(self, patches):        # (B, 576, d_vis): ViT-L/14 at 336 px, penultimate layer
        return self.net(patches)       # (B, 576, d_llm): spliced between the text embeddings
```

### 11.3.4. Qwen-VL and Qwen2-VL: Resolution and Position

Qwen-VL (Bai et al. 2023) connected the $1.9$-billion-parameter OpenCLIP ViT-bigG to the Qwen-7B language model through a single cross-attention layer with $256$ learnable queries (a resampler), adding 2D position encodings in the cross-attention so that the compressed tokens keep track of where they come from. It raised the input resolution to $448 \times 448$ and added grounding: bounding boxes are written as text, normalized coordinates between special tokens, so the model can both read and output locations, which helps OCR, counting and localization. Training ran in three stages: pre-training on image–text pairs with the language model frozen, multi-task pre-training on higher-resolution captioning, VQA, grounding and OCR data with all parameters trainable, and supervised fine-tuning for dialogue.

Qwen2-VL (Wang et al. 2024) removed the fixed resolution.

- Naive dynamic resolution: the ViT (with 2D rotary position embeddings) processes an image at its native resolution and aspect ratio into a variable number of patches of $14 \times 14$ pixels, and an MLP merges each $2 \times 2$ group of neighboring tokens into one, so that one visual token covers $28 \times 28$ pixels; a $224 \times 224$ image becomes $64$ tokens (plus two delimiter tokens), a large document page several thousand.
- Videos are sampled at two frames per second, and pairs of consecutive frames are merged by a 3D convolution, so that images and videos share one encoder.

**Definition 11.3.4 (Multimodal Rotary Position Embedding)** **Multimodal rotary position embedding** (M-RoPE) generalizes the **rotary position embedding** of Definition 6.4.3 by giving every token a position triple $(t, h, w)$ and splitting the rotated coordinate pairs of queries and keys into three groups, rotated by the temporal, height and width components respectively. Text tokens receive $t = h = w$ equal to their sequence index, which reduces M-RoPE to the ordinary 1D RoPE; the patches of an image share $t$ and take their row and column as $h$ and $w$; video frames increase $t$; the token after a visual block continues from the largest position used so far plus one.

The attention score between two visual tokens thus depends on their relative offset in time, height and width separately, the analogue for images and video of the relative-position property of RoPE. Qwen2.5-VL (2025) added window attention in the ViT and tied the temporal positions to absolute time, so that the model can locate events in seconds; Qwen3-VL (2025) continued the line.

### 11.3.5. Connector Design

| Interface | Visual tokens | Spatial detail | Typical use | Main trade-off |
|---|---|---|---|---|
| linear or MLP projector | as many as patches (high) | high | simple alignment (LLaVA) | bandwidth and cost |
| Q-Former | fixed $K$ | selected by queries | frozen modules (BLIP-2) | information bottleneck |
| cross-attention resampler | fixed $K$ | selected by queries | variable resolutions (Qwen-VL, Flamingo) | compression bias |
| none (native tokens) | variable | potentially high | unified modeling (§11.4) | sequence length |

Systematic comparisons (MM1, McKinzie et al. 2024) found that the design of the connector matters much less than the image resolution, the number of visual tokens and the quality of the encoder and data; most open models of 2025–2026 therefore use an MLP projector with dynamic resolution and some token merging, rather than query-based compression.

## 11.4. Native and Unified Models

### 11.4.1. Connector-Based versus Native Multimodality

| Connector-based | Native or unified |
|---|---|
| vision encoder → connector → LLM | text, image and audio tokens in one sequence |
| visual features are compressed and projected before language modeling | cross-modal attention is native to the sequence model |
| strong reuse of pre-trained parts; failures are easy to localize | one model can both understand and generate |
| generation of images or audio needs separate, modality-specific models | the balance of token types becomes a central problem |

Native models offer more bandwidth between modalities and more integration, at a higher training cost.

### 11.4.2. Generation Differs from Understanding

Understanding and generation reward different properties of a representation.

- Understanding rewards semantic invariance and evidence extraction: the representation of a dog should not change much when the lighting or the viewpoint changes. Contrastive encoders such as CLIP and SigLIP are trained for exactly this and discard the rest.
- Generation rewards local fidelity, diversity, controllability and perceptual quality: every texture and every pixel of the dog must be reproducible. Reconstruction-trained tokenizers (vector-quantized autoencoders, [4.7.10](/4.7.10)) keep this information but encode semantics poorly.

A unified model must decide where to share parameters and where to keep specialization. One response is to decouple the visual encoders: Janus and Janus-Pro (DeepSeek, 2024–2025) read images for understanding with a SigLIP encoder and produce images through the codebook of a VQ tokenizer, while a single Transformer processes both. Another is to mix objectives: Transfusion (Meta, 2024) trains one Transformer with the next-token loss on text and a diffusion loss on continuous image patches.

### 11.4.3. Chameleon: Early Fusion

**Definition 11.4.1 (Early Fusion)** In a multimodal model with **early fusion**, the inputs of all modalities are converted into tokens of a shared vocabulary or embedding space at the input, and a single backbone processes the interleaved sequence from the first layer; with *late fusion* separate encoders process the modalities and their representations are combined only at a later stage, as in a dual encoder or a connector model.

Chameleon (Meta, 2024; $7$ and $34$ billion parameters) is an early-fusion model. An image tokenizer encodes a $512 \times 512$ image into $1024$ discrete tokens from a codebook of $8192$ entries, which are added to the text vocabulary; documents with any interleaving of text and images are then modeled autoregressively by one Transformer, which can therefore read and write both. The main difficulty was training stability: the norms of activations grew in the competition between modalities, and the model diverged late in training. It was stabilized by normalizing queries and keys before attention (QK-norm), by reordering the normalization layers and by an auxiliary loss that keeps the softmax normalizer near one (z-loss). Balancing token types and sequence length remains the central challenge of the design.

### 11.4.4. Emu3: Next-Token Prediction Across Modalities

Emu3 (BAAI, 2024) trained a single Transformer from scratch with next-token prediction on a mixture of text, image and video tokens. Its vision tokenizer compresses a video clip of $4$ frames at $512 \times 512$ pixels, or a single image, into $4096$ discrete tokens (fourfold temporal and eightfold spatial compression in each direction) from a codebook of $32\,768$ entries. Without diffusion and without a CLIP encoder, it reported image generation comparable with SDXL and perception comparable with connector models such as LLaVA-1.6, supporting the claim in its title that next-token prediction alone suffices. The price is sequence length: thousands of tokens per image make generation slow compared with a diffusion model in a compact latent space.

OpenAI described the image generation of GPT-4o (March 2025) as native to the multimodal model, and in 2025–2026 image generation and editing inside a multimodal assistant became standard; the architectures of these proprietary systems are not published.

## 11.5. Audio

### 11.5.1. Audio as a Token Sequence

Raw waveforms are high-rate continuous signals: one second of $24\,\mathrm{kHz}$ audio has $24\,000$ samples. A **spectrogram**, the magnitude of a short-time Fourier transform on a mel-frequency scale, exposes the time–frequency structure at about $100$ frames per second but remains dense and continuous; it is the input of speech recognizers. For language modeling, audio is compressed into discrete tokens.

**Definition 11.5.1 (Neural Audio Codec)** A **neural audio codec** is an autoencoder for audio whose encoder maps the waveform to a sequence of latent vectors $\boldsymbol{z}_1, \boldsymbol{z}_2, \dots$ at a low frame rate, whose quantizer replaces each vector by codebook indices, and whose decoder reconstructs the waveform; it is trained with reconstruction, perceptual and adversarial losses. Its quantizer usually performs **residual vector quantization** (RVQ) with $Q$ codebooks $\{\boldsymbol{c}^{(q)}_k\}_{k=1}^K$: with $\boldsymbol{r}_0 = \boldsymbol{z}$,
$$
k_q = \arg\min_k\bigl\|\boldsymbol{r}_{q-1} - \boldsymbol{c}^{(q)}_k\bigr\|, \qquad \boldsymbol{r}_q = \boldsymbol{r}_{q-1} - \boldsymbol{c}^{(q)}_{k_q}, \qquad \hat{\boldsymbol{z}} = \sum_{q=1}^Q\boldsymbol{c}^{(q)}_{k_q},
$$
so that each codebook quantizes the residual left by the previous ones, and each frame is represented by $Q$ indices $(k_1, \dots, k_Q)$.

The first codebooks capture the coarse content of the signal and later ones finer detail, so the bitrate can be chosen by keeping only the first $Q'$ codebooks; with frame rate $f$, the bitrate is $f\,Q\log_2 K$ bits per second.

**Example 11.5.1** EnCodec (Meta, 2022) at $24\,\mathrm{kHz}$ produces $75$ frames per second with codebooks of $K = 1024$ entries ($10$ bits). With $Q = 2$ codebooks the bitrate is $75 \times 2 \times 10 = 1500$ bits per second, with $Q = 8$ it is $6\,\mathrm{kbps}$, with $Q = 32$ it is $24\,\mathrm{kbps}$, compared with $384\,\mathrm{kbps}$ for the 16-bit samples of the raw signal. A language model over the $8$-codebook tokens, however, sees $75 \times 8 = 600$ tokens per second, $18\,000$ for a 30-second utterance. Mimi, the codec of Moshi (§11.5.5), lowers the frame rate to $12.5\,\mathrm{Hz}$ with $8$ codebooks of $2048$ entries: $12.5 \times 8 \times 11 = 1100$ bits per second and $100$ tokens per second.

:::

Two kinds of audio tokens are distinguished. *Semantic* tokens, obtained for example by **k-means clustering** of the hidden states of a self-supervised speech model (HuBERT, w2v-BERT, WavLM), capture phonetic content and long-range structure but discard the speaker's voice. *Acoustic* tokens from a codec preserve timbre, prosody and local detail and are needed to reconstruct the sound. A language-model backbone can predict audio tokens when this hierarchy is meaningful and decodable.

### 11.5.2. Speech Recognition: Whisper

Whisper (Radford et al. 2023) showed that weak supervision at scale gives robust speech recognition. It is an encoder–decoder Transformer, a **sequence-to-sequence model** whose encoder reads a log-mel spectrogram of a 30-second window (after two convolutional layers) and whose decoder writes text tokens. It was trained on $680\,000$ hours of audio paired with transcripts found on the web, covering English and $96$ other languages, for several tasks at once: multilingual transcription, translation into English, language identification, voice activity detection and timestamp prediction. The task is specified by special tokens at the start of the decoder sequence (language, "transcribe" or "translate", with or without timestamps), the same interface for all tasks. Whisper did not beat specialized models on their own benchmark, but it made far fewer errors on unseen data distributions, approaching human robustness, and its encoder became the standard audio encoder of later audio language models.

### 11.5.3. Language Modeling of Speech and Sound

- AudioLM (Borsos et al. 2022) models audio as a hierarchy of tokens in three stages, each an autoregressive Transformer: semantic tokens (k-means on w2v-BERT features) for long-range structure and content; coarse acoustic tokens (the first SoundStream codebooks) conditioned on them; fine acoustic tokens (the remaining codebooks), which restore voice identity, prosody and recording conditions. Given a few seconds of speech or piano, it continues them with consistent voice and style, without any text.
- AudioPaLM (Rubenstein et al. 2023) extends the vocabulary of the PaLM-2 text model by audio tokens and fine-tunes it, so that one decoder reads and writes both text and speech: it performs speech recognition, speech-to-text and speech-to-speech translation, and, combined with AudioLM's acoustic stages, can keep the voice of the source speaker in the translation.
- AudioGen (Kreuk et al. 2023) generates general sounds (barking, sirens, footsteps) from text: an autoregressive Transformer over the tokens of a neural audio codec, conditioned on text embeddings of a T5 encoder, with classifier-free guidance. MusicGen (2023) generates music the same way and introduced a *delay pattern*, in which codebook $q$ is shifted by $q - 1$ steps so that all codebooks of a frame can be predicted in parallel with a delay rather than flattened into $Q$ times as many steps.
- Text-to-speech (TTS) followed the same route. VALL-E (Microsoft, 2023) treated TTS as language modeling of codec tokens conditioned on the phonemes and on a three-second recording of the target speaker, which it imitates without fine-tuning. Current systems such as CosyVoice predict semantic speech tokens with a language model and turn them into acoustic features with a flow-matching decoder; instruction-controlled TTS lets the user describe the speaker, emotion and scene in natural language and inserts paralinguistic events (laughter, a cough, a scornful snort) where the text and instruction call for them.

### 11.5.4. Audio Understanding LLMs

General audio–language models combine speech, music, environmental sounds and temporal events in the connector design of §11.3.

- SALMONN (Tang et al. 2023) connects two encoders, Whisper for speech and BEATs for general audio events, to the Vicuna language model through a window-level Q-Former, and fine-tunes the language model with **low-rank adaptation**.
- Qwen-Audio (Chu et al. 2023) connects a Whisper-initialized encoder to Qwen-7B and trains it on more than $30$ audio tasks in a unified instruction format, with hierarchical tags that tell the model which task, language and output format are expected, so that tasks with different annotation conventions do not interfere. Its successors Qwen2-Audio (2024) and Qwen2.5-Omni (2025), which reads text, images, audio and video and answers in both text and streaming speech, follow the same line.

### 11.5.5. Full-Duplex Dialogue: Moshi

A cascade of speech recognition, language model and TTS has two weaknesses for conversation: latency (each stage waits for the previous one; typical totals are several seconds) and loss of everything that is not words (emotion, emphasis, timing). GPT-4o (May 2024) processed audio end to end and answered in about $320\,\mathrm{ms}$ on average, close to human turn-taking. Human dialogue is moreover full duplex: listeners interrupt, overlap and give short feedback ("mm-hm", called backchanneling) while the other person speaks.

**Definition 11.5.2 (Full-Duplex Speech Model)** A **full-duplex speech model** listens and speaks at the same time: it models the incoming audio stream of the user and its own outgoing audio stream as synchronized parallel streams, producing output at every time step whether or not the user is speaking, rather than alternating strictly between listening and answering turns.

Moshi (Kyutai, Défossez et al. 2024) is such a model. Its components are a $7$-billion-parameter text language model (Helium); the Mimi codec at $12.5\,\mathrm{Hz}$, whose first codebook is trained by **knowledge distillation** from the non-causal speech model WavLM to carry semantic tokens, while the remaining $7$ RVQ levels carry acoustic detail; and a hierarchical generator: a large temporal Transformer runs once per $80\,\mathrm{ms}$ frame over the history of both streams, and a small depth Transformer predicts the codebooks of the frame one after another. In the *inner monologue*, Moshi predicts time-aligned text tokens of its own speech before the audio tokens, which improves the linguistic quality. The theoretical latency is $160\,\mathrm{ms}$ (one frame plus one frame of acoustic delay), about $200\,\mathrm{ms}$ in practice.

Full duplex creates new failure modes:

- the system starts speaking while the user is still forming an instruction;
- echo of its own voice, background noise and overlapping speech corrupt the input stream;
- fast responses leave less room for deliberation and increase **hallucination**;
- the assistant fails to yield, to backchannel, to interrupt appropriately, or to recover after the user barges in;
- acoustic fidelity does not imply semantic grounding: natural-sounding speech can carry wrong content.

## 11.6. Video

### 11.6.1. Video as Spatio-Temporal Tokens

A video is a sequence of images with an additional time axis, and video tokenization must choose the frame rate, the spatial resolution, the temporal window and the pooling. A video of $F$ frames with $S$ visual tokens per frame produces
$$
N = F \times S
$$
tokens: one hour at one frame per second with $258$ tokens per frame (the rate used by Gemini models) gives $9.3 \times 10^5$ tokens, nearly a context window of one million. Temporal information can be represented by frame order and position encodings (such as M-RoPE, Definition 11.3.4), by motion features, by temporal attention, or by video tokenizers that compress several frames into one token. Video is not image understanding repeated over time: the model must represent events, causality, state change and duration, and uniform frame sampling either loses motion detail or creates too many tokens.

![Visual token budgets. Left: tokens per square image against its side length for patch sizes 14 and 16 (the $336$-pixel image of LLaVA-1.5 gives 576 tokens, the $224$-pixel image of the original ViT 196), for patch size 14 with $2 \times 2$ merging as in Qwen2-VL, and for the fixed budgets of a 32-query Q-Former and a 256-query resampler. Right: tokens of a video against its duration for three sampling choices; at one frame per second and 258 tokens per frame, a context of one million tokens holds about an hour.](./plots/token-budget.py)

### 11.6.2. Video Understanding and Long-Video Memory

Video-LLaVA (Lin et al. 2024) aligns image and video representations before projecting them into the language model: its image and video encoders (from LanguageBind) are both pre-aligned to a common language space, so one shared projector serves both, and joint training on images and videos helps each. The language model reasons about time through the order of the tokens of $8$ sampled frames in its context.

Long videos need more. With $N = F \times S$ tokens, full attention costs $O(N^2)$, uniform sampling misses rare events, and pooling can erase boundaries between events and the identity of objects. A practical pipeline samples frames, encodes them, compresses redundant tokens over time, keeps memory at several time scales and retrieves what the question needs:

| Memory level | Content |
|---|---|
| local working memory | high-resolution tokens of the current clip |
| episodic memory | compressed clips, scene changes, recent history |
| semantic memory | events, entities, timestamps and links to evidence |

MovieChat (Song et al. 2024) consolidates redundant tokens of adjacent frames from a short-term memory into a long-term memory; LongVU (Shen et al. 2025) removes frames that are similar to their neighbors, keeps full resolution only for frames relevant to the text query and reduces the spatial tokens of the rest. Benchmarks such as Video-MME (Fu et al. 2024; videos from $11$ seconds to $1$ hour) test whether the evidence survives across durations and task types. Models with contexts of a million tokens (Gemini, since 2024) process an hour of video directly, which shifts the problem from memory to cost.

### 11.6.3. Video Generation

A single good frame is not enough for video generation: objects must remain coherent over time; the model must represent appearance, motion, camera movement and interaction; text prompts specify the semantics but under-specify the dynamics; image-to-video models inherit the appearance from the input image but must infer plausible motion; and consistency over many frames requires memory of the identity and state of objects.

VideoPoet (Kondratyuk et al. 2024) treats video generation as language modeling: a decoder-only Transformer predicts discrete tokens of a video tokenizer (MAGVIT-v2) and of an audio tokenizer (SoundStream), conditioned on text, image or video tokens. One autoregressive interface covers text-to-video, image-to-video, stylization, inpainting and outpainting, and video-to-audio, and the model can extend a video by predicting its continuation.

Most leading video generators, however, are diffusion models ([4.7.10](/4.7.10)) over the latent space of a video autoencoder. Make-A-Video (Meta, 2022) extended an image diffusion model with temporal layers trained on unlabeled video, without paired text–video data. Sora (OpenAI, 2024) is a diffusion Transformer over *spacetime patches* of a compressed video latent: given noisy patches and conditioning such as a text prompt, it is trained to predict the clean patches, and because any video becomes a set of patches, it trains on videos and images of varying duration, aspect ratio and resolution. Veo 3 (Google, May 2025) and Sora 2 (September 2025) generate synchronized sound together with the video, and open models such as HunyuanVideo (Tencent, 2024) and Wan (Alibaba, 2025) follow the same latent-diffusion-Transformer design; systems such as Vidu (Shengshu and Tsinghua University) offer controls for character consistency across shots and for interpolating between given first and last frames.

### 11.6.4. Predicting in Latent Space: V-JEPA 2

Generating every pixel is not necessary when the goal is to learn the structure of the world for perception and prediction. V-JEPA 2 (Assran et al., Meta, 2025) is a **joint-embedding predictive architecture** ([Definition 48.5.2](/7.16.48#def-48.5.2)) for video: a ViT encoder of about one billion parameters is trained on more than a million hours of internet video to predict the representations of masked space-time regions from the visible ones, with the loss computed in representation space. The targets come from a target encoder whose weights are an **exponential moving average** of the encoder's, which provides stable targets and prevents the collapse to a constant representation; the predictor learns spatial and temporal regularities. The model focuses on objects, motion and relations that matter downstream, and its features reached the state of the art in motion understanding and action anticipation at the time.

In a second stage (V-JEPA 2-AC), the encoder is frozen and an action-conditioned predictor is trained on less than $62$ hours of unlabeled robot videos with the robot's actions, to predict the representation of the next frame from the current representation and action. A robot arm can then plan: it searches for the sequence of actions whose predicted representation comes closest to the representation of a goal image, executes the first action and replans. In this way V-JEPA 2-AC performed zero-shot pick-and-place in laboratories that were not in its training data. Predictive learning thus bridges representation learning and world modeling (§11.7).

| | Pixel prediction | Latent prediction |
|---|---|---|
| target | the next frame or the masked pixels | the representation of the next frame or the masked region |
| capacity spent on | low-level appearance (texture, lighting, noise) | semantic and physical structure |
| output | viewable video | no image; needs a separate decoder to visualize |
| typical use | generation, simulation for humans | representations, prediction for planning |

## 11.7. World Models and Embodied Models

### 11.7.1. World Models

A predictive representation becomes a world model when its predictions depend on actions: observations $x_1, \dots, x_t$ are summarized in a latent state $z_t$, an action-conditioned transition predicts $z_{t+1}$ or $x_{t+1}$, and this transition is the bridge from understanding to planning, control and interactive simulation.

**Definition 11.7.1 (World Model)** A **world model** of an environment with observations $x_t$ and actions $a_t$ is a learned model consisting of an encoder that summarizes the history in a latent state $z_t = e(x_{\le t})$, a transition model $p(z_{t+1} \mid z_t, a_t)$, and optionally a decoder $p(x_t \mid z_t)$ and a reward or task-progress model $p(r_t \mid z_t)$. It predicts how the environment changes under actions, so that an agent can imagine the consequences of possible action sequences before acting in the real environment.

Learned world models were used in **reinforcement learning** long before foundation models (Ha and Schmidhuber 2018; the Dreamer agents of Hafner et al., which learn behavior entirely from imagined trajectories). An agent with a world model can plan by model-predictive control: for candidate action sequences $a_{t:t+H}$ it rolls the transition model forward, scores the imagined outcome (predicted return, or distance of the predicted state to a goal state as in V-JEPA 2-AC), executes the first action of the best sequence and repeats.

### 11.7.2. Genie: Generative Interactive Environments

Genie (Bruce et al., DeepMind, 2024) learned a controllable environment model from videos without any action labels. It was trained on about $30\,000$ hours of videos of 2D platform games from the internet and has three parts, all built from spatio-temporal Transformers:

1. a video tokenizer (a VQ autoencoder) that turns frames into discrete tokens;
2. a latent action model that looks at frames $x_t$ and $x_{t+1}$ and infers which of only $8$ discrete latent actions explains the change; it is trained jointly with a decoder that must predict $x_{t+1}$ from the past frames and this action, so the action code is forced to capture what changes controllably between frames;
3. a dynamics model ($11$ billion parameters in total for the largest model) that predicts the tokens of the next frame from the past frame tokens and the latent action, iteratively.

At inference the latent action model is discarded: a user (or an agent) chooses one of the $8$ latent actions at each step, and the dynamics model generates the next frame, so that an image, even a sketch, becomes a playable world. The learned actions turned out to be consistent (one code moves the character left in every game), and the same latent actions could be used to imitate behavior from videos of unseen games. Genie 2 (December 2024) extended this to 3D environments, and Genie 3 (August 2025) generates interactive worlds in real time at $720\mathrm{p}$ and $24$ frames per second that remain consistent for minutes, the step from video generation to an interactive "world".

### 11.7.3. Embodied Multimodal Models: PaLM-E and RT-2

In an embodied model, visual grounding is judged by whether the robot takes the right action, not only by whether it describes the scene correctly; the loop is observation and instruction, grounded state, action, new observation.

PaLM-E (Driess et al. 2023) injects continuous observations (images through a ViT, robot states, object-centric scene representations) into the embedding space of the PaLM language model, as "multimodal sentences" in which observation embeddings take the place of words. The largest version, PaLM-E-562B, combines the $540$-billion-parameter PaLM with the $22$-billion-parameter ViT. It answers visual questions and, for robots, writes plans in language (a sequence of steps such as "pick up the green block"), which low-level control policies execute; language thereby expresses goals, constraints and task decomposition. Training on a mixture of robot and web vision–language data transferred knowledge between tasks, and the largest model showed zero-shot multimodal **chain-of-thought** reasoning.

**Definition 11.7.2 (Vision–Language–Action Model)** A **vision–language–action model** (VLA) is a multimodal model, usually initialized from a pre-trained vision–language model, that maps camera images and a language instruction directly to low-level robot actions, which it outputs as tokens of its vocabulary or, in later designs, through a continuous action decoder.

RT-2 (Brohan et al., Google DeepMind, 2023) introduced the term. It represents each action as text: the change in position and rotation of the end effector, the gripper opening and a termination flag, each continuous dimension discretized into $256$ bins, form a string of $8$ integers such as "1 128 91 241 5 101 127 217". The vision–language models PaLI-X ($55$ billion parameters) and PaLM-E ($12$ billion) were fine-tuned on robot trajectories together with their original web-scale vision–language data (co-fine-tuning), so that they did not forget the web knowledge. At inference the output tokens are de-tokenized into actions and executed in closed loop, at one to three steps per second for the largest model. RT-2 generalized to unseen objects and instructions far better than models trained only on robot data and could carry out instructions that require web knowledge or reasoning ("move the banana to the sum of two plus one", "pick up the object that could be used as an improvised hammer").

Later VLAs addressed the limits of action tokens. OpenVLA (2024) is an open $7$-billion-parameter VLA trained on the $970$ thousand robot episodes of the Open X-Embodiment collection; $\pi_0$ (Physical Intelligence, 2024) adds an "action expert" that generates chunks of continuous actions by flow matching (a relative of diffusion, [4.7.10](/4.7.10)) at up to $50$ steps per second, which suits dexterous tasks such as folding laundry; Gemini Robotics (Google DeepMind, 2025) and NVIDIA's GR00T N1 (2025) brought the approach to general-purpose and humanoid robots. Data are the bottleneck: robot trajectories are scarce compared with web text and images, which is why world models and learning from unlabeled video (Genie, V-JEPA 2) are pursued.

## 11.8. Data, Evaluation and Trade-offs

### 11.8.1. Data Mixtures for Multimodal Pre-training

Each kind of data teaches something different:

| Data | Teaches | Weakness |
|---|---|---|
| image–caption pairs | broad semantic coverage, zero-shot recognition | weak compositional supervision; captions are short and noisy |
| interleaved image–text documents (web pages, papers) | reading, layout, multi-image and long-context reasoning, few-shot use | weak alignment between a given image and nearby text |
| instruction data | task format, response behavior, dialogue | small, often synthetic |
| text-only data | preserves language reasoning and world knowledge | — |
| video, audio and action data | temporal structure, grounding, control | expensive, harder to clean |

MM1 (McKinzie et al., Apple, 2024) measured the effect of the mixture: caption data mainly improve zero-shot captioning, interleaved data are essential for few-shot and text-rich tasks, and text-only data keep the language ability from degrading; a mixture with roughly equal parts of captioned images and interleaved documents and a smaller share of text worked best. Image resolution, encoder capacity and data mattered most; the connector design, as noted in §11.3.5, mattered little. Since 2024 the data of open models increasingly consist of synthetic captions re-written by strong models, documents and charts rendered with known content, and OCR and grounding data, because their dense supervision is what connector models lack.

### 11.8.2. Evaluation

| Axis | What is measured | Examples of benchmarks |
|---|---|---|
| perception | recognition, OCR, localization, grounding | MME (perception and cognition, yes/no questions) |
| reasoning | compositionality, mathematics, science, multi-step inference | MMMU (about $11\,500$ college-level questions from $30$ subjects with images) |
| video | short and long video understanding | Video-MME |
| audio | speech, sound and music understanding and reasoning | MMAU, AudioBench |
| generation | fidelity, diversity, controllability, temporal consistency | human preference comparisons, automatic image–text alignment scores |
| interaction | latency, turn-taking, interruption recovery, long-context memory | full-duplex dialogue benchmarks |
| embodiment | action success, safety, transfer to new environments | RLBench (multi-task manipulation in simulation), CALVIN (long-horizon language-conditioned manipulation, generalization to unseen environments and task combinations) |

Multimodal benchmarks share the problems of text benchmarks ([4.7.7](/4.7.7#sec-7.7.2)), contamination and saturation, and add one of their own: many questions can be answered without looking at the image, from the text and the language model's prior knowledge. MMStar (Chen et al. 2024) found such samples in several popular benchmarks and kept only questions that require the visual input. Hallucination about images (describing objects that are not there) is measured separately, for example by POPE, which asks yes/no questions about the presence of objects.

### 11.8.3. Architectural Trade-offs

| Design axis | Lightweight connector | Native or unified model |
|---|---|---|
| integration cost | low | high |
| reuse of pre-trained modules | strong | more limited |
| cross-modal bandwidth | controlled bottleneck | potentially high |
| generation | usually by separate, modality-specific models | more naturally unified |
| debuggability | failures easier to isolate | failures harder to attribute |
| token and compute cost | often lower | often higher |

In practice the two ends have converged. By 2026 the leading proprietary models (the GPT, Gemini and Claude families) accept images and documents as input, several of them also audio and video, and some generate images and speech within the same assistant; OpenAI describes GPT-6 Astra (September 2026) as understanding spoken instructions and visual information and carrying out complex interactions. Their architectures are not published. Open models such as the Qwen-VL and Qwen-Omni series typically still pair a ViT encoder with dynamic resolution and an MLP connector with a large language model, trained end to end through several stages, and add streaming speech output. Reasoning has entered perception: since OpenAI's o3 (April 2025), models "think with images", cropping, zooming and re-examining parts of an image inside their **chain-of-thought**, trained with the **reinforcement learning** methods of [4.7.9](/4.7.9). The open problems are the ones this chapter has met repeatedly: the cost of visual tokens for documents and long videos, the gap between understanding and generation, real-time interaction, and grounding in action, for which data remain scarce.

## Summary

- A multimodal model infers a task-relevant state from heterogeneous inputs. Its design answers four questions: the unit of representation (patches, frames, codec tokens, latents), alignment (contrastive loss, projection, queries), the place of interaction (early fusion, connector, cross-attention, memory) and the objective (understanding, generation, control).
- A **vision Transformer** turns an image into $N = HW/P^2$ tokens; resolution and patch size trade detail against quadratic attention cost, and dynamic resolution adapts the token count to the image.
- CLIP (Definition 11.2.1) aligns images and text by the symmetric contrastive loss, Eq. (11.1), over the $N \times N$ similarity matrix of a batch; it enables zero-shot transfer (Definition 11.2.2) with classifiers written in language, but aligns only global semantics. SigLIP replaces the softmax by pairwise sigmoid losses, Eq. (11.2).
- Connector models (Definition 11.3.1) join a pre-trained vision encoder and a language model by a small interface: BLIP-2's Q-Former with fixed queries (Definition 11.3.2), LLaVA's projector with visual instruction tuning data generated by a text-only model (Definition 11.3.3), Qwen-VL's resampler with grounding, and Qwen2-VL's dynamic resolution with M-RoPE (Definition 11.3.4). Resolution and data matter more than the connector type.
- Native models (Chameleon, Emu3) tokenize all modalities into one sequence with early fusion (Definition 11.4.1) and can both understand and generate; understanding favors invariant semantic features, generation reconstructive detail, which motivates decoupled encoders (Janus) or mixed objectives (Transfusion).
- Audio is tokenized by neural codecs with residual vector quantization (Definition 11.5.1) into semantic and acoustic tokens; Whisper gives robust recognition from weak supervision, AudioLM, AudioPaLM, AudioGen and codec-based TTS model audio as language, audio LLMs attach audio encoders to language models, and Moshi (Definition 11.5.2) listens and speaks at once with about $200\,\mathrm{ms}$ latency.
- Video multiplies tokens, $N = F \times S$; understanding needs compression and memory at several time scales, generation needs temporal consistency (VideoPoet autoregressively; Sora, Veo and open models by latent diffusion), and V-JEPA 2 learns by predicting in latent space rather than pixels.
- A world model (Definition 11.7.1) predicts the latent consequences of actions and supports planning; Genie learns latent actions from unlabeled video. PaLM-E plans in language from embedded observations, and vision–language–action models (Definition 11.7.2) such as RT-2 output robot actions as tokens.
- Data mixtures combine captions, interleaved documents, instructions, text and temporal data; evaluation spans perception, reasoning, generation, interaction and embodiment and must check that questions really need the image. Connectors are cheap, reusable and debuggable; native models offer bandwidth and unified generation at higher cost.

## Questions

1. A model uses a ViT with patch size $14$. How many visual tokens does a $448 \times 448$ image produce, with and without the $2 \times 2$ token merging of Qwen2-VL, and by what factor does merging reduce the cost of self-attention over these tokens in the language model?

   **Answer** Without merging $N = (448/14)^2 = 32^2 = 1024$ tokens; with $2 \times 2$ merging $16^2 = 256$. Self-attention cost grows as $N^2$, so merging reduces it by $(1024/256)^2 = 16$ (and the feed-forward cost, linear in $N$, by $4$).

2. Why does CLIP benefit from very large batches, and how does SigLIP's loss, Eq. (11.2), change this?

   **Answer** In Eq. (11.1) each image is contrasted with the $N - 1$ other captions of the batch. More negatives make the task harder and the gradient more informative (more of them are similar, "hard" negatives), and the InfoNCE bound on the mutual information between the two embeddings is at most $\log N$, so a small batch limits what the loss can express. The softmax couples all entries of a row and column, so the full $N \times N$ similarity matrix must be computed across all devices. SigLIP scores every pair independently with a logistic loss; there is no normalization over the batch, the loss can be computed in blocks on each device, and it works well already at moderate batch sizes, although large batches still help.

3. An audio codec runs at $50$ frames per second with $4$ residual codebooks of $2048$ entries. Compute its bitrate and the number of tokens of a 30-second clip if all codebooks are flattened into one sequence. How does MusicGen's delay pattern change the number of autoregressive steps?

   **Answer** Each index has $\log_2 2048 = 11$ bits, so the bitrate is $50 \times 4 \times 11 = 2200$ bits per second. Thirty seconds give $1500$ frames and, flattened, $6000$ tokens, hence $6000$ sequential steps. With the delay pattern, codebook $q$ is shifted by $q - 1$ frames and all four codebooks are predicted in parallel at each step, so generation takes $1500 + 3 = 1503$ steps; the cost is that codebook $q$ of a frame is predicted without seeing the higher codebooks of the same frame, only those of earlier frames.

4. Why can a model whose image tokens come from a VQ autoencoder generate good images and still understand them worse than a connector model with a SigLIP encoder?

   **Answer** The VQ tokenizer is trained to reconstruct pixels, so its tokens encode texture, color and exact layout, much of which is irrelevant to the meaning of the image, and similar-meaning images can have very different tokens. A contrastive encoder is trained to map images with similar descriptions to nearby vectors and discards appearance details, which is what recognition, OCR-free question answering and retrieval need. The language model must then learn the semantics of the VQ tokens from its own data, while the connector model inherits them from contrastive pre-training on billions of pairs. This is the motivation for decoupled encoders (Janus) and for tokenizers trained with semantic as well as reconstruction objectives.

5. (Open question) You must build an assistant that answers questions about scanned multi-page contracts and about one-hour meeting recordings with slides. Which design choices from this chapter would you make?

   **Answer** Possible points. Documents: OCR-level detail requires high resolution, so use dynamic resolution with tiles or native-resolution patches and token merging rather than a fixed 32-query bottleneck; train with dense OCR, layout and grounding data so that answers can cite locations; for many pages, encode pages separately and retrieve the relevant ones. Meetings: transcribe speech with a robust recognizer or an audio encoder of the Whisper type, keep timestamps, sample slides only at scene changes rather than uniformly, and store events and entities in a memory indexed by time; retrieve evidence for each question instead of placing an hour of video tokens into the context. Evaluate on questions that cannot be answered without the visual or audio input, and measure hallucinated citations.

6. RT-2 outputs actions as text tokens. Name two limitations of this representation and how later vision–language–action models address them.

   **Answer** First, speed: each action requires several autoregressive decoding steps of a model with tens of billions of parameters, so control runs at only a few steps per second, too slow for dexterous or dynamic tasks; $\pi_0$ generates whole chunks of future actions at once with a flow-matching action expert, reaching tens of steps per second. Second, precision: discretizing each dimension into 256 bins limits resolution and treats neighboring bins as unrelated classes; continuous action decoders (flow matching or diffusion) model smooth, multimodal action distributions directly. A further limitation is data: action tokens must be learned from scarce robot trajectories, which motivates co-training with web data and learning from unlabeled video and world models.
