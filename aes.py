# aes.py - AES-128 implementation (NIST compliant)

from utils import S_BOX, INV_S_BOX, RCON, bytes_to_matrix, matrix_to_bytes, galois_mult


class AES:
    def __init__(self, key: bytes):
        if len(key) != 16:
            raise ValueError("Key must be 16 bytes (AES-128)")
        self.round_keys = self._expand_key(key)

    def _expand_key(self, key: bytes) -> list:
        """Key schedule expansion"""
        w = [list(key[i : i + 4]) for i in range(0, 16, 4)]
        for i in range(4, 44):
            temp = w[i - 1][:]
            if i % 4 == 0:
                temp = temp[1:] + temp[:1]
                temp = [S_BOX[x >> 4][x & 0x0F] for x in temp]
                temp[0] ^= RCON[i // 4][0]
            w.append([a ^ b for a, b in zip(w[i - 4], temp)])

        # Create 11 round keys as matrices
        keys = []
        for i in range(11):
            flat = [w[i * 4 + j][k] for j in range(4) for k in range(4)]
            keys.append(bytes_to_matrix(flat))
        return keys

    def _add_round_key(self, state: list, round_key: list) -> list:
        return [[state[r][c] ^ round_key[r][c] for c in range(4)] for r in range(4)]

    def _sub_bytes(self, state: list) -> list:
        return [[S_BOX[b >> 4][b & 0x0F] for b in row] for row in state]

    def _inv_sub_bytes(self, state: list) -> list:
        return [[INV_S_BOX[b >> 4][b & 0x0F] for b in row] for row in state]

    def _shift_rows(self, state: list) -> list:
        state[1] = state[1][1:] + state[1][:1]
        state[2] = state[2][2:] + state[2][:2]
        state[3] = state[3][3:] + state[3][:3]
        return state

    def _inv_shift_rows(self, state: list) -> list:
        state[1] = state[1][3:] + state[1][:3]
        state[2] = state[2][2:] + state[2][:2]
        state[3] = state[3][1:] + state[3][:1]
        return state

    def _mix_columns(self, state: list) -> list:
        new_state = [[0] * 4 for _ in range(4)]
        for c in range(4):
            s = [state[r][c] for r in range(4)]
            new_state[0][c] = galois_mult(2, s[0]) ^ galois_mult(3, s[1]) ^ s[2] ^ s[3]
            new_state[1][c] = s[0] ^ galois_mult(2, s[1]) ^ galois_mult(3, s[2]) ^ s[3]
            new_state[2][c] = s[0] ^ s[1] ^ galois_mult(2, s[2]) ^ galois_mult(3, s[3])
            new_state[3][c] = galois_mult(3, s[0]) ^ s[1] ^ s[2] ^ galois_mult(2, s[3])
        return new_state

    def _inv_mix_columns(self, state: list) -> list:
        new_state = [[0] * 4 for _ in range(4)]
        for c in range(4):
            s = [state[r][c] for r in range(4)]
            new_state[0][c] = (
                galois_mult(0x0E, s[0])
                ^ galois_mult(0x0B, s[1])
                ^ galois_mult(0x0D, s[2])
                ^ galois_mult(0x09, s[3])
            )
            new_state[1][c] = (
                galois_mult(0x09, s[0])
                ^ galois_mult(0x0E, s[1])
                ^ galois_mult(0x0B, s[2])
                ^ galois_mult(0x0D, s[3])
            )
            new_state[2][c] = (
                galois_mult(0x0D, s[0])
                ^ galois_mult(0x09, s[1])
                ^ galois_mult(0x0E, s[2])
                ^ galois_mult(0x0B, s[3])
            )
            new_state[3][c] = (
                galois_mult(0x0B, s[0])
                ^ galois_mult(0x0D, s[1])
                ^ galois_mult(0x09, s[2])
                ^ galois_mult(0x0E, s[3])
            )
        return new_state

    def encrypt_block(self, block: bytes) -> bytes:
        """Encrypt one 16-byte block"""
        state = bytes_to_matrix(block)
        state = self._add_round_key(state, self.round_keys[0])
        for r in range(1, 10):
            state = self._sub_bytes(state)
            state = self._shift_rows(state)
            state = self._mix_columns(state)
            state = self._add_round_key(state, self.round_keys[r])
        state = self._sub_bytes(state)
        state = self._shift_rows(state)
        state = self._add_round_key(state, self.round_keys[10])
        return matrix_to_bytes(state)

    def decrypt_block(self, block: bytes) -> bytes:
        """Decrypt one 16-byte block"""
        state = bytes_to_matrix(block)
        state = self._add_round_key(state, self.round_keys[10])
        for r in range(9, 0, -1):
            state = self._inv_shift_rows(state)
            state = self._inv_sub_bytes(state)
            state = self._add_round_key(state, self.round_keys[r])
            state = self._inv_mix_columns(state)
        state = self._inv_shift_rows(state)
        state = self._inv_sub_bytes(state)
        state = self._add_round_key(state, self.round_keys[0])
        return matrix_to_bytes(state)
