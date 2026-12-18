# Cryptography Investigation Notes

## Modified AES / GF(2)
The investigation treated a modified substitution mechanism as a system of binary equations. Over GF(2), addition is XOR. A linear system can be written as `A x = b`.

A reproducible solver should document bit and byte ordering, how observations map to equations, matrix rank and consistency, uniqueness of the solution, and independent validation against additional known input/output pairs. Do not assume ordinary AES properties apply to a modified substitution layer.

## Shamir Secret Sharing
For threshold `t`, shares are points on a polynomial of degree at most `t - 1` over a finite field:
`f(x) = s + a1*x + ... + a(t-1)*x^(t-1)`
The secret is `f(0)`. Reconstruct using Lagrange interpolation over the scheme's finite field. Division means multiplication by a modular inverse, not floating-point division.

When auditing an implementation, inspect coefficient generation, randomness source, field selection, share indexing, reuse of randomness and serialization.

## MD5
MD5 is a legacy hash with known collision weaknesses. It is unsuitable for password storage because it is fast and lacks a password-specific work factor. Modern applications should use Argon2id, scrypt or bcrypt with unique salts and appropriate parameters.
