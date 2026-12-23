'''Text helpers shared by commands that affect multiple services.'''

from collections.abc import Sequence


def quote_services(names: Sequence[str]) -> str:
    '''
    Join names as `'a'`, `'a' and 'b'` or `'a', 'b' and 'c'`.

    Raise `ValueError` when `names` is empty.
    '''
    if not names:
        raise ValueError('at least one service name is required')
    quoted = [f'\'{name}\'' for name in names]
    if len(quoted) == 1:
        return quoted[0]
    return f'{', '.join(quoted[:-1])} and {quoted[-1]}'


def service_noun(count: int) -> str:
    '''Return `service` for one item otherwise `services`.'''
    return 'service' if count == 1 else 'services'
