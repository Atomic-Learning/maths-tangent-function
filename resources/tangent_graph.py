#!/usr/bin/env python3
"""
Generate a graph showing the tangent function.
Outputs to tangent-graph.png in the same directory.
"""

import matplotlib.pyplot as plt
import numpy as np

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(12, 6), dpi=150)

# Generate angle values, avoiding asymptotes at odd multiples of π/2
# Plot multiple segments to avoid the discontinuities
segments = []
for k in range(-2, 3):
    # Each segment is between -π/2 + kπ and π/2 + kπ
    start = -np.pi/2 + k*np.pi + 0.01
    end = np.pi/2 + k*np.pi - 0.01
    phi_segment = np.linspace(start, end, 500)
    tan_phi = np.tan(phi_segment)
    ax.plot(phi_segment, tan_phi, color='purple', linewidth=2.5, alpha=0.8)

# Add horizontal line at y=0
ax.axhline(y=0, color='k', linewidth=0.8, alpha=0.5)

# Add vertical asymptotes at odd multiples of π/2
for k in range(-2, 3):
    asymptote_x = np.pi/2 + k*np.pi
    ax.axvline(x=asymptote_x, color='red', linewidth=1.5, linestyle='--', alpha=0.5)

# Grid
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)

# Set labels
ax.set_xlabel('Angle (radians)', fontsize=12, fontweight='bold')
ax.set_ylabel('Value', fontsize=12, fontweight='bold')

# Set x-axis ticks at key angles
pi_ticks = [-2*np.pi, -3*np.pi/2, -np.pi, -np.pi/2, 0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]
pi_labels = [r'$-2\pi$', r'$-\frac{3\pi}{2}$', r'$-\pi$', r'$-\frac{\pi}{2}$', 
             r'$0$', r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$']
ax.set_xticks(pi_ticks)
ax.set_xticklabels(pi_labels, fontsize=11)

# Set y-axis ticks
ax.set_yticks([-2, -1, 0, 1, 2])
ax.set_yticklabels(['-2', '-1', '0', '1', '2'], fontsize=11)

# Set limits
ax.set_xlim(-2*np.pi, 2*np.pi)
ax.set_ylim(-3, 3)

# Add legend
ax.plot([], [], color='purple', linewidth=2.5, label=r'$\tan \phi$', alpha=0.8)
ax.plot([], [], color='red', linewidth=1.5, linestyle='--', label='Asymptotes', alpha=0.5)
ax.legend(loc='upper right', fontsize=12, framealpha=0.95)

# Add vertical lines at key angles
for angle in [-2*np.pi, -np.pi, 0, np.pi, 2*np.pi]:
    ax.axvline(x=angle, color='gray', linestyle=':', linewidth=0.8, alpha=0.4)

plt.tight_layout()
plt.savefig('tangent-graph.png', dpi=150, bbox_inches='tight', facecolor='white')
print("Generated: tangent-graph.png")
plt.close()
