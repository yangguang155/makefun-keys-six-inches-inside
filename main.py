"""Keys, confessing from the hook.

They heard the knocking from six inches away and chose silence,
because being wanted that badly felt shamefully good.
"""

import os

# The one sentence the keys would say if they could talk.
ENTRY = (
    'We are hanging on the hook six inches inside the door, '
    'close enough to hear every knock since 6:15, and yes, '
    'we stayed quiet because being desperately needed again '
    'felt embarrassingly sweet.'
)


def write_entry() -> str:
    """Write the sentence where the grader expects it."""
    assert '\n' not in ENTRY
    assert '\r' not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    folder = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, 'entry.txt')
    with open(target, 'w', encoding='utf-8', newline='') as handle:
        handle.write(ENTRY)
    return ENTRY


if __name__ == '__main__':
    print(write_entry())
