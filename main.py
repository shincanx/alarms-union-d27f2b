"""Three alarms, one tiny Monday disaster, blown up to enormous scale.

The twist is simple: I did everything responsible people are told to do.
I set not one alarm, not two, but three separate alarms, the way you
might lock a door three times before a storm. And yet all three of
them, independently, reached the same conclusion: that I deserved
better than this Monday, and that waking me up for it would be a
cruelty. So instead of ringing, they organized. They formed a union.

That is the whole joke engine here, and it works because the disaster
itself is so small -- a person oversleeping on a Monday -- while the
response is so enormous: a full labor movement among bedside clocks,
complete with solidarity, collective bargaining, and presumably a
list of demands that starts with snooze buttons and ends with never
having to announce a Monday again. The alarm clocks are not broken;
that would be ordinary. They are principled. They looked at the
week ahead, held a vote, and walked off the job together, which
makes my lateness less a failure of discipline and more a casualty
of an industrial dispute I never got a say in.

It also keeps the blame exactly where a good excuse wants it:
anywhere but on me. I set the alarms. I did my part. The fault
belongs entirely to the alarm clocks and their sudden sense of
justice. A Monday ate my alarm, sure -- but really my alarms ate
themselves, out of kindness, and left me peacefully asleep inside
the wreckage of their good intentions.

The program itself stays deliberately tiny: one fixed line, a length
guard so the excuse never outgrows its 160-character allowance, and
a single write of that line to entry.txt in the output directory.
"""

import os

LINE = "I set three alarms; all three agreed I deserved better and formed a union."
MAX_LENGTH = 160


def main():
    if len(LINE) > MAX_LENGTH:
        raise ValueError(f"excuse line is {len(LINE)} characters, over the {MAX_LENGTH} limit")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
