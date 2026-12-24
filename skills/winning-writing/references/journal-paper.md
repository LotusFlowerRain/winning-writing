# Journal and conference papers

**Contents:** AI and integrity rules (read first) · One paper, one idea · Order of work · The pattern that repeats · Section by section · Worked abstract · Sentences reviewers can follow · Tense, voice, certainty · If English is not your first language · Cover letter · Reply to reviewers · Checklist

## AI and integrity rules: read this first

- **Disclose.** Medical journals that follow the ICMJE ask authors to say at submission whether and how they used AI tools. Elsevier wants a short declaration before the reference list when AI rewrote sentences, reorganised text or translated it. Plain spelling and grammar checkers are exempt there. Springer Nature's pages do not agree with each other about copy editing, so declare it.
- **Check the journal's own page every time.** Rules change, and some fields and conferences are stricter.
- **AI cannot be an author,** and an AI answer is not a source to cite.
- **Never invent** data, results, statistics, methods or references. Where a citation is needed, write `[CITE: what the source must show]` and let the person supply it. Open every reference you suggest, and confirm that it exists and says what you claim.
- **Background, reasons and benefits are claims too.** While polishing, do not add a mechanism, an explanation, a weakness of earlier methods, or a use that the draft does not state. It may be plausible and still be false for this study, and the authors would have to defend it. The new opening sentence counts too: build it from the problem the draft states, and use a bracket if the draft states none. Put any suggestion in brackets, such as `[why this works, if you have evidence]`.
- **Do not change a number, or make a claim stronger, while editing language.** Weaken a claim that the evidence cannot support, and say that you did. If a sentence can be read two ways, ask.
- **Keep confidential text out.** Do not take in a manuscript the person is reviewing for a journal, or a co-author's unpublished data, without permission.

A declaration they can adapt:

> While preparing this work, the authors used [tool, version] to [improve the English of the introduction and discussion]. The authors reviewed and edited the text and take full responsibility for the content.

## One paper, one idea

Finish this sentence before anything else: "We show that ___, which matters because ___." If it needs two "ands", you may have two papers. The title, abstract, figures and conclusion should all say the same thing.

Write for a reader who is intelligent, busy, and new to your corner of the field. Explain the idea the way you would at a whiteboard: the problem, why it is hard, your idea, how you know it works, how it compares. Do not tell the story of your two years in the lab. Take the reader by the shortest road.

## Order of work

1. The one-sentence claim.
2. The figures, in the order that proves it. Give each a title that states the finding.
3. An outline: one sentence for each paragraph.
4. Methods and results.
5. Discussion.
6. Introduction.
7. Abstract, then title.

Spend your time where the readers are. Far more people see the title, abstract and figures than the methods. Start writing early, because writing shows you which experiment is missing.

## The pattern that repeats

Good papers repeat one pattern at every scale: **context, content, conclusion.**

| Scale | Context | Content | Conclusion |
|---|---|---|---|
| Whole paper | Introduction: what is unknown | Results | Discussion: what we now know |
| Section | The question | The data | The answer |
| Paragraph | First sentence sets the topic | The evidence | Last sentence says what to remember |

When a paragraph is hard to follow, one of the three is usually missing, or the conclusion comes before the reader is ready for it.

This looks like the reverse of an email, where the point comes first. It is not. The title and the abstract already gave the reader the point.

## Section by section

**Title.** State the finding or the method in words a neighbouring field knows. "Comparing neighbouring sensors removes most false alarms in bridge monitoring" beats "A novel approach to bridge health monitoring".

**Abstract.** Six moves, about 150 to 250 words, or the journal's limit:
1. The field, in one or two sentences any scientist can follow.
2. The background a neighbouring specialist needs.
3. The problem: what is not known or not possible.
4. "Here we show": the main result, with its number.
5. What this changes compared with what people thought or did before.
6. Why it matters more widely, and the main limit if there is room.

**Introduction.** Open with a concrete case of the problem, not with "X has attracted much attention". Narrow, paragraph by paragraph, to the gap. Then say what you did and list your contributions. Each contribution should be a claim that someone could prove wrong, with the section where the proof is.
- Weak: "We propose a novel filter and study its performance."
- Strong: "The filter removes 70% of false alarms without missing a fault (Section 4)."

Cite the work the reader needs in order to understand the gap. Keep the detailed comparison for later, once they know your idea. Be generous to earlier authors. It costs you nothing.

**Methods.** Enough for a competent stranger to repeat the work: materials, settings, sample sizes, software versions, and the reason for any unusual choice.

**Results.** Each subsection asks a question, shows the data, and answers it. Subheads and figure titles state findings: "The filter keeps every true fault up to 40% noise", not "Filter performance". Give units and uncertainty. Report what did not work if it affects the claim.

**Discussion.** The first paragraph answers the question from the introduction. Then cover what limits the result, how it fits or conflicts with earlier work, and what someone should do next. Do not repeat the results, and do not claim more than the data allow. "Further research is needed" is empty unless you say which research.

## Worked abstract

Invented study and numbers.

**Before**

> With the rapid development of infrastructure, bridge health monitoring has attracted more and more attention in recent years. In this paper, a novel filter is proposed to solve the problem of false alarm. A large number of experiments were carried out. The results show that the proposed method has a good performance and has great significance for practical engineering.

**After**

> Sensors on bridges are meant to warn of damage, but most of the alarms they raise are false. Operators respond by raising the alarm threshold, which can hide real faults. It has been unclear whether false alarms can be removed using only the sensors already in place. Here we show that comparing each sensor with its two nearest neighbours removes 70% of false alarms on a two-span test bridge and keeps all 12 faults we introduced. Earlier filters achieved a similar reduction only by adding temperature sensors to every span. Because our method needs no new hardware, operators could test it on bridges now in service. We studied one bridge type, and long-span bridges may behave differently.

**What changed:** the opening describes a real problem instead of the field's popularity. The gap is explicit. The result has a number and a comparison. "Good performance" became a fact, and "great significance" became a consequence. The limit is stated before a reviewer finds it.

The author of this example supplied the threshold problem, the earlier filters and the hardware point. If the draft in front of you has no material for one of the six moves, leave a bracket that says what is needed, or skip that move. If all the draft says about the background is that the field is growing, drop that and open with the problem, as a bracket if you must. If it lacks the number, write `[X%]` and ask. A short, true abstract beats a complete one that you made up.

## Sentences reviewers can follow

Based on Gopen and Swan's work on what readers expect:

1. **Keep the verb close to its subject.** Long material between them gets skipped.
2. **Start with what the reader already knows, and end with what is new.** This links each sentence to the one before.
3. **Put the most important words at the end.** Readers give the end of a sentence the most weight.
4. **Put the action in the verb.** "We measured", not "a measurement was made".
5. **One job for each sentence and each paragraph.**

> Weak: The filter, which was designed to operate on data from sensors that had already been installed on the bridge and which compares each sensor with its neighbours, removed 70% of false alarms.
>
> Better: The filter compares each sensor with its neighbours. It needs no new sensors, and it removed 70% of false alarms.

Define each abbreviation once, and use as few as you can. Keep one name for one thing: if it is a "filter" in Section 1, it is not an "algorithm" in Section 3.

## Tense, voice, certainty

| Use | For |
|---|---|
| Past | What you did and found: "We tested", "The error fell" |
| Present | What is generally true, and what a figure shows: "Figure 2 shows" |
| Present perfect | What the field has done so far: "Several groups have measured" |

"We" is normal in most journals and makes clear who did what. Passive is fine in Methods when the actor does not matter. Follow the journal if it says otherwise.

Match the verb to the evidence:

| Evidence | Say |
|---|---|
| Direct, repeated, controlled | shows, demonstrates |
| Strong but indirect | indicates, suggests |
| One case, or a trend | is consistent with, may |
| Your speculation | "We speculate that", in the discussion only |

One hedge is enough. "May possibly suggest" says nothing.

## If English is not your first language

This is a real cost, not a personal failing. In a survey of 908 environmental scientists, among researchers with one English paper, about 36 to 38% of non-native speakers had been rejected because of their English, compared with 14% of native speakers. About 43% were often asked to improve their English during revision, compared with 3%.

- Get the logic right in any language first. Grammar is the easy part to fix.
- Collect useful sentences from five well-written papers in your target journal. Copy the structure, never the words.
- Ask a colleague outside your field to mark every place where they got lost. That matters more than spelling.
- Read `clear-english.md` for the patterns that editors notice most.
- Do the language check before submission, not after the first review.

## Cover letter

Under 200 words, to the editor by name:

1. What you show, in one sentence with the result.
2. Why this journal's readers need it.
3. What was known before, and what is new.
4. Required statements: not under review elsewhere, conflicts of interest, AI use, suggested reviewers if they ask.

Do not paste the abstract. Do not call the work "novel" or "groundbreaking".

## Reply to reviewers

Reviewers check whether they were heard. Make that easy to see.

1. Open with a short summary of the main changes, then answer every comment in order. If one comment holds two points, answer both.
2. Show three things in three styles: the reviewer's words, your reply, the changed text.
3. Start each reply with the answer. "Yes. We added this test (Section 4.2)."
4. Quote the new text, with line numbers. State what changed. "We have addressed this" is not an answer.
5. Do what is asked when you reasonably can. If you ran a requested test and it adds nothing, report the result in the reply and explain why it stays out of the paper.
6. When a reviewer misunderstood, take it as proof that the text was unclear, and fix the text.
7. When you disagree, be brief and polite, and bring data.
8. If a comment makes you angry, write the angry reply in a file nobody will see. Wait two days, then write the real one.

> **Reviewer 2, comment 3.** *The authors tested only one bridge type.*
>
> **Reply.** We agree that this limits the claim. We now say so in the abstract and discuss it in Section 5.
>
> **Changed text (lines 212 to 214).** "We studied one bridge type, and long-span bridges may behave differently."

## Checklist

- [ ] Can I state the claim in one sentence, and do the title, abstract and conclusion all say it?
- [ ] Does the abstract contain the main result, with a number?
- [ ] Is every contribution a claim someone could test, with a section number?
- [ ] Do figure titles and subheads state findings?
- [ ] Does each paragraph have context, content and conclusion?
- [ ] Is each claim only as strong as its evidence?
- [ ] Can I point to where the authors said each fact, reason and benefit in the text?
- [ ] Have I opened every reference?
- [ ] Are the limits stated?
- [ ] Is AI use declared the way this journal asks?
- [ ] Has someone outside the project read it and marked where they got lost?
