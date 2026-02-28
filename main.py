import math


def chip_thickness_ratio(t1, t2):
    return t1 / t2


def shear_angle_from_ratio(r, alpha_deg):
    alpha = math.radians(alpha_deg)
    numerator = r * math.cos(alpha)
    denominator = 1 - r * math.sin(alpha)
    phi = math.atan(numerator / denominator)
    return math.degrees(phi)


def merchant_shear_angle(alpha_deg, beta_deg):
    return 45 + (alpha_deg / 2) - (beta_deg / 2)


def friction_coefficient(beta_deg):
    beta = math.radians(beta_deg)
    return math.tan(beta)


def friction_angle(mu):
    return math.degrees(math.atan(mu))


def friction_force(Fc, Ft, alpha_deg):
    alpha = math.radians(alpha_deg)
    return Fc * math.sin(alpha) + Ft * math.cos(alpha)


def normal_force(Fc, Ft, alpha_deg):
    alpha = math.radians(alpha_deg)
    return Fc * math.cos(alpha) - Ft * math.sin(alpha)


def resultant_force(Fc, Ft):
    return math.sqrt(Fc**2 + Ft**2)


def shear_force(Fc, Ft, phi_deg):
    phi = math.radians(phi_deg)
    return Fc * math.cos(phi) - Ft * math.sin(phi)


def normal_force_shear_plane(Fc, Ft, phi_deg):
    phi = math.radians(phi_deg)
    return Fc * math.sin(phi) + Ft * math.cos(phi)


def shear_area(t1, w, phi_deg):
    phi = math.radians(phi_deg)
    return (t1 * w) / math.sin(phi)


def shear_stress(Fs, As):
    return Fs / As


def cutting_power(Fc, V):
    return Fc * V


def main():
    Fc = float(input("Enter Cutting Force Fc (N): "))
    Ft = float(input("Enter Thrust Force Ft (N): "))
    alpha = float(input("Enter Rake Angle alpha (deg): "))
    beta = float(input("Enter Friction Angle beta (deg): "))
    t1 = float(input("Enter Uncut Chip Thickness t1 (mm): "))
    t2 = float(input("Enter Chip Thickness t2 (mm): "))
    w = float(input("Enter Width of Cut w (mm): "))
    V = float(input("Enter Cutting Speed V (m/s): "))

    r = chip_thickness_ratio(t1, t2)
    phi_ratio = shear_angle_from_ratio(r, alpha)
    phi_merchant = merchant_shear_angle(alpha, beta)
    mu = friction_coefficient(beta)
    F = friction_force(Fc, Ft, alpha)
    N = normal_force(Fc, Ft, alpha)
    R = resultant_force(Fc, Ft)
    Fs = shear_force(Fc, Ft, phi_ratio)
    Fn = normal_force_shear_plane(Fc, Ft, phi_ratio)
    As = shear_area(t1, w, phi_ratio)
    tau = shear_stress(Fs, As)
    P = cutting_power(Fc, V)

    print("\n--- RESULTS ---")
    print("Chip Thickness Ratio:", r)
    print("Shear Angle (from ratio):", phi_ratio)
    print("Shear Angle (Merchant):", phi_merchant)
    print("Friction Coefficient:", mu)
    print("Friction Force:", F)
    print("Normal Force:", N)
    print("Resultant Force:", R)
    print("Shear Force:", Fs)
    print("Normal Force on Shear Plane:", Fn)
    print("Shear Area:", As)
    print("Shear Stress:", tau)
    print("Cutting Power:", P)


if __name__ == "__main__":
    main()
