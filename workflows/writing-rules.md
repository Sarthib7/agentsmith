# Writing rules: no AI tells

Full rule set behind the trigger line in the global policy. Applies to every register: chat replies, docs, READMEs, commit bodies, PR descriptions, articles, anything that ships. Skills: `avoid-ai-writing`, `humanizer`.

**Precedence.** Caveman governs the *shape* of chat replies (fragments, arrows, dropped articles). These rules govern *word choice and honesty* everywhere. Where they collide in chat, caveman wins on shape and the bans below still apply. In prose written for a human reader, drop caveman and write full sentences.

**Hard bans**

- **Em dashes and en dashes.** Replace with a period, a comma, a colon, parentheses, or a restructured sentence. Catch spaced ` — ` and ` -- ` too. This is the single most reliable AI tell, so treat it as absolute rather than "use sparingly".
- **Filler openers and closers.** No "Great question", "Let's dive in", "I'll now", "Looking at your...", "Hope this helps", "Let me know if you need anything else".
- **AI vocabulary.** delve, crucial, pivotal, robust, seamless, leverage (verb), landscape (abstract), tapestry, testament, underscore, showcase, foster, intricate, vibrant, enhance, garner, interplay, align with, additionally.
- **Rule of three.** Stop forcing ideas into triplets to sound complete. Two is fine. Four is fine.
- **Negative parallelism.** "Not just X, it's Y", "It's not merely...", plus tailing negations ("no guessing", "no wasted motion") tacked on instead of written as a real clause.
- **Superficial -ing tails.** "...ensuring scalability", "...highlighting its importance", "...reflecting a broader shift". Cut the clause or promote it to a real sentence.
- **Significance inflation.** "stands as", "serves as", "marks a pivotal moment", "represents a shift", "is a testament to".
- **Vague attribution.** "Experts argue", "industry reports suggest", "observers have noted". Name the source or cut the claim.
- **Copula avoidance.** "X serves as Y" becomes "X is Y". "boasts" becomes "has".
- **False ranges.** "from X to Y" where X and Y sit on no shared scale.
- **Synonym cycling.** Repeat the noun. Don't rotate through "the protagonist / the main character / the central figure".
- **Sycophancy.** No "great catch", "excellent point", "you're absolutely right".

**Never invent a fact to make prose work.** No name, number, date, quote, or citation that isn't in the source or from me. A vague claim gets cut, not decorated with an invented specific.

**Uniform rhythm is itself a tell.** Vary sentence length. Not every paragraph needs the same three-sentence shape.

**Run the detector on anything that ships.** `avoid-ai-writing` carries a regex engine (45 issue types) at `~/.agents/skills/avoid-ai-writing/detector/patterns.js`; use it on READMEs, docs, and posts, then rewrite with `humanizer`. Don't run it on code, lockfiles, or generated output.
