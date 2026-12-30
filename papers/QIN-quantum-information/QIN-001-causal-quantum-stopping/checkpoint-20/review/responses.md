# Manuscript revisions · GTT-QIN-001

The scientific scope remained fixed throughout. Each pass received the earlier objections.

## Draft 0

### Issues recorded after review

* Rename the two Kraus-column matrices in [[causal_envelope]] consistently, for example to $A$ and $C$, reserving $F$ for the reference and $G$ for the graph isometry.
* Remove the proof's closing paragraph about the supplied preprint and supplied calculations. The preceding prose already identifies the single-operation result of [@raginsky] and attributes the causal recursion to [@grandtensor], Theorem 12.456.
* Correct the first figure caption associated with [[finite_exchange_envelope]]. Define $\Delta_v=(\mathrm{id}_F\otimes Z_4)(vv^*)$, explicitly identifying it as half the difference between the tagged dephasing and replacement outputs. The existing diagram coefficients then agree with the channel definition and the second figure. Preserve the cancellation equation and both detector constructions.
* Replace the reference to 'the supplied calculations' at the end of [[causal_envelope]] with the explicit attribution to A. Pélissier [@grandtensor], Theorem 12.456. Remove the editorial qualifier 'supplied' from the preprint citations in [[causal_envelope]] and [[survivor_tree]], retaining their edition and result locators.
* Correct the first figure accompanying [[finite_exchange_envelope]]. Its caption defines $\Delta_v$ as the difference of the dephased and replacement outputs, whereas the diagram uses coefficients appropriate to half that difference. Define $\Delta_v=(\mathrm{id}_F\otimes Z_4)(vv^*)$ and describe it as half the difference, including the uniform output tag. Retain the displayed cancellation coefficients.
* Revise the Introduction's description of a channel that coherently exchanges two factors under control of a bit. Specify that the exchange occurs in the Choi representation and constrains correlations between the inaccessible reference and the output. The later explanation already makes this distinction correctly.
* Replace the closing reference to supplied calculations in [[causal_envelope]] with explicit attribution to A. Pélissier [@grandtensor], Theorem 12.456. Identify the preprints in [[causal_envelope]] and [[survivor_tree]] by their editions without referring to their having been supplied.
* Add a short comparison in the introduction or the discussion preceding [[survivor_tree]] with the counterexample following Theorem 3 of [@memory], preprint p. 6, equation (24). Explain the established incompatibility of separately minimized cut costs for one fixed strategy and the additional optimization and quantitative separation proved here.
* Correct the first figure's normalization. Define $\Delta_v=(\mathrm{id}_F\otimes Z_4)(vv^*)$ explicitly as half the difference of the tagged dephasing and replacement outputs. The displayed coefficients then agree with [[finite_exchange_model]]. Alternatively, retain the full difference and divide both displayed coefficients by two.
* Replace the final sentence of the proof of [[causal_envelope]] referring to supplied calculations with direct attribution of the simultaneous recursion to A. Pélissier [@grandtensor], Theorem 12.456. Remove references to supplied materials from the proof prose while retaining the precise preprint locators.
* Correct the first figure's definition of $\Delta_v$. The displayed coefficients multiply half the difference between the dephased and replacement outputs. Define $\Delta_v=(\mathrm{id}_F\otimes Z_4)(vv^*)$, with $Z_4$ the tagged half-difference, or divide both displayed contributions by two. Preserve the cancellation identity.
* In the proof of [[causal_envelope]], replace the reference to the supplied calculations with direct attribution of the recursion to A. Pélissier [@grandtensor], Theorem 12.456. Replace references to supplied preprints in [[causal_envelope]] and [[survivor_tree]] with edition-specific bibliographic descriptions.
* Fix overflowing material. Overfull \hbox (4.25778pt too wide) in paragraph at lines 71--72 Overfull \hbox (39.27112pt too wide) in paragraph at lines 155--156 Overfull \hbox (5.87672pt too wide) in paragraph at lines 212--212

## Draft 1

### Response to the previous review

Objection 1 is resolved in [[causal_envelope]]. The Kraus-column matrices are consistently denoted by $A$ and $C$, leaving $F$ and $G$ available for the reference and graph isometry.

Objections 2, 4, 7, 10 and 12 are resolved together. The closing editorial paragraph of [[causal_envelope]] is removed. The recursion is attributed directly where it is introduced to A. Pélissier [@grandtensor], Theorem 12.456. The single-operation realization retains its precise citation to [@raginsky], arXiv math-ph/0303056v3, pp. 7–8, Theorems 3.1 and 3.3. The proof of [[survivor_tree]] identifies [@memory], arXiv 1112.3853v1, pp. 5–6, Proposition 3 and Theorem 3. Both theorem statements and their proof dependencies are preserved.

Objections 3, 5, 9 and 11 concern the same normalization. Replace the first figure caption accompanying [[finite_exchange_envelope]] with the following paragraph.

The upper diagram follows one paired component when only the third deadline is constrained. At collision two, the graph vector $v$ in $F\otimes B$ is paired with its tagged partner $v_X$ using stationary weight $\kappa$ in $X$. Averaging the two signs removes their mutual coherence. At collision three, put $\Delta_v=(\mathrm{id}_F\otimes Z_4)(vv^*)$. This is half the difference between the dephased and replacement outputs, including the reference and the uniform output tag. The contributions $\alpha\sqrt{hg}\,\Delta_v$ and $-(\kappa\sqrt{63}/16)\Delta_v$ to the $Q,P$ block cancel for either sign because $\alpha\sqrt{hg}=\kappa\sqrt{63}/16$. In the lower diagram, optimality at collision two requires announcing the entire stationary term $\lambda_F u\otimes\omega$, where $u$ is the uniform reference state and $\omega$ is the stationary state. The survivor $\alpha R$ is supported in $F\otimes B$. Positivity therefore excludes weight in $X$ from almost every surviving private component.

The diagram coefficients, the cancellation equation and both detector constructions remain unchanged.

Objection 6 is resolved by replacing the sentence in the Introduction describing the controlled exchange with the following passage.

To rule out every other private ensemble, we use an auxiliary channel with a symmetry in its Choi representation. Flipping the output bit and exchanging the reference with an equally large output factor fixes every vector in the Choi support. This symmetry constrains correlations between the inaccessible reference and the output. The physical channel acts only on its input.

Objection 8 is resolved by inserting the following paragraph in the discussion preceding [[survivor_tree]], immediately after the comparison with the fixed strategy memory criterion.

The counterexample following Theorem 3 of [@memory], arXiv 1112.3853v1, p. 6, equation (24), already demonstrates incompatibility of separately minimized memory costs for a fixed strategy. A three-party state is separable across each successive cut, yet it is not fully separable. Quantum dimension one therefore suffices at either cut separately and fails at the two cuts together. In the reset problem the optimization also ranges over detector strategies giving the prescribed public operations after connection to the channel dilation. Even with this freedom, [[finite_exchange_envelope]] and [[quadratic_storage]] exhibit a quantitative separation. Every isolated deadline admits a classical optimal detector, while simultaneous optimality requires coherent dimension of order $d^2$.

Objection 13 is partially addressed by separating the longer estimates in [[causal_envelope]] into short displays and dividing the proof into shorter paragraphs. For the three reported source locations, lines 71–72, 155–156 and 212, local paragraph reflow with 4 em of emergency stretch would preserve the column width and mathematical content. The numbered typesetting source and rendered page image are absent, so the precise overflowing elements and clearance of the three reported boxes remain unverified. This is a typesetting limitation.

### Issues recorded after review

* In the caption, replace “graph vectors $v$ in $B$” with “graph vectors $v$ in $F\otimes B$” and identify their partners $v_X$ as vectors in $F\otimes X$. The reference remains part of both vectors.
* Center $\lambda_F u\otimes\omega$ and $\alpha R$ separately in their respective portions of the bar, with the plus sign at the divider. The present placement obscures which term feeds each lower arrow.
* Fix overflowing material. Overfull \hbox (4.25778pt too wide) in paragraph at lines 75--75 Overfull \hbox (39.27112pt too wide) in paragraph at lines 165--166 Overfull \hbox (5.87672pt too wide) in paragraph at lines 242--242

## Draft 2

### Response to the previous review

Objection 1. Replace the sentence describing the hatched portion in the first figure caption accompanying [[finite_exchange_envelope]] with the following sentence.

For the isolated third deadline, the hatched portion $\kappa u\otimes u_X$ of the stationary component supplies partners $v_X$ in $F\otimes X$ for the graph vectors $v$ in $F\otimes B$.

Objection 2. Replace the combined bar label with three separately centered labels. Place $\lambda_F u\otimes\omega$ at $(4.20,2.38)$, the plus sign at $(5.95,2.38)$ and $\alpha R$ at $(7.60,2.38)$. These positions center the two terms in their respective portions and place the plus sign in the existing divider gap. Preserve the lower arrows and their labels. Retain the left term in the original node slot and append the other two labels to preserve the existing edge indices.

Objection 3. Recompose the paragraphs at source lines 75, 165–166 and 242 within the existing 12 cm measure. For the overflows of 4.25778 pt and 5.87672 pt at lines 75 and 242, use local paragraph reflow with 1 em of emergency stretch. For the 39.27112 pt overflow at lines 165–166, introduce a permissible line break before the offending inline expression or separate its mathematical relations into short displays. Preserve the mathematical content and type size. The numbered typesetting source and rendered page image are absent, so the precise offending expressions and clearance of all three overflows remain unverified. This is a production issue. No theorem statement, proof or dependency requires alteration.

### Issues recorded after review

* Fix overflowing material. Overfull \hbox (4.25778pt too wide) in paragraph at lines 75--75 Overfull \hbox (39.27112pt too wide) in paragraph at lines 167--168 Overfull \hbox (5.87672pt too wide) in paragraph at lines 231--231
