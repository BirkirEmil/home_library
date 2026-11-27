# Example project diary entry

This is an example, not a record of your group's work. Create a separate Markdown file (`.md`) for each daily meeting, named `YYYY-MM-DD.md` (for example, `2026-12-08.md`). If you hold more than one meeting on the same day, add the time, for example, `2026-12-08-0915.md`.

Commit the new diary entry after each meeting. Adapt the wording and layout to your group, but include all four sections below. List each person's plans in priority order, highest priority first, and review outstanding tasks at the next meeting.

On-site attendance is expected. If someone needs to join remotely as an exception, note it under Attending and include any timing that affects the group's plans.

## Meeting information

**Date and time:** 8 December 2026, 09:15  
**Attending:** Anna, Blær, Sara, and Jón (all on-site)

## Project status

Since the previous meeting, we created the initial classes for `Book`, `PhysicalCopy`, and `LibraryBranch`. We also added basic functionality for registering books and physical copies.

While working on the data model, we realized that a book and a physical copy must be represented separately. A `Book` stores information such as title, ISBN, authors, and category, while each `PhysicalCopy` has its own identifier and belongs to a specific branch.

We decided that availability should be determined from the state of the physical copies rather than stored directly on the book.

## Individual updates

### Anna

**What I was doing yesterday:** I worked on the book search design and reviewed the existing `Book` class.

**Am I stuck? Why?** No.

**What I plan to do today:**

1. Implement searching for books by title and ISBN.
2. Review with Blær how loans should update physical copy availability.

### Blær

**What I was doing yesterday:** I reviewed how loans and physical copy availability might fit into the data model.

**Am I stuck? Why?** Yes. I’m not sure whether loan status should be stored on `PhysicalCopy` or in a separate `Loan` class. I need to agree on the data model with Anna before I can finish reviewing the availability logic.

**What I plan to do today:**

1. Discuss the loan data model with Anna.
2. Add support for authors and categories.

### Sara

**What I was doing yesterday:** I discussed with Jón how books and physical copies should be stored.

**Am I stuck? Why?** No.

**What I plan to do today:**

1. Pair with Jón to implement loading and saving books and physical copies to text files.

### Jón

**What I was doing yesterday:** I discussed with Sara how books and physical copies should be stored.

**Am I stuck? Why?** No.

**What I plan to do today:**

1. Pair with Sara to implement loading and saving books and physical copies to text files.
2. Write tests for saving and loading data.

## State of the group

The group feels that the workload is divided fairly. We agreed to summarize important decisions in Discord so everyone can refer back to them.

We would like to ask the instructors whether every group member is expected to understand all parts of the code, or mainly the parts they have worked on.