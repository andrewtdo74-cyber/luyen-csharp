string ten = "An";
int mau = 100;
int dan = 36;
int dem = 1;
string vuKhi = "Pistol";
const int MauToiDa = 100;
const int SatThuong = 20;
const int BangDan = 12;
const int MauWalker = 60;
const int SoWalker = 8;
const int MauRunner = 35;

Console.WriteLine("====================================");
Console.WriteLine("        ZOMBIE TOWN SURVIVAL");
Console.WriteLine("====================================");
Console.WriteLine();
Console.WriteLine("  (x_x)     (x_x)     (x_x)");
Console.WriteLine("  /|_|\\     /|_|\\     /|_|\\");
Console.WriteLine("   / \\       / \\       / \\");
Console.WriteLine();
Console.Write("Radio: ");
Console.WriteLine("\"Khoa cua lai. Chung dang toi!\"");
Console.WriteLine();
Console.WriteLine($"Nguoi song sot: {ten}");
Console.WriteLine($"Mau: {mau}/{MauToiDa}\tDan: {dan}\tDem: {dem}");
Console.WriteLine($"Vu khi: {vuKhi}, moi vien {SatThuong} sat thuong");
Console.WriteLine();
Console.WriteLine("1. Choi");
Console.WriteLine("2. Huong dan");
Console.WriteLine("0. Thoat");

Console.WriteLine();
int tongMau = SoWalker * MauWalker;
int danCan = tongMau / SatThuong;
Console.WriteLine($"Du bao: {SoWalker} Walker, tong {tongMau} mau, can {danCan} vien.");
Console.WriteLine($"Ban co {dan} vien = {dan / BangDan} bang day va {dan % BangDan} vien le.");
double phatRunner = Math.Ceiling((double)MauRunner / SatThuong);
Console.WriteLine($"Meo: Runner {MauRunner} mau, can {phatRunner} phat moi guc.");
Console.WriteLine();
Console.WriteLine($"--- DEM {dem} ---");
string tenZombie = "Walker";
int mauZombie = MauWalker;
Console.WriteLine($"{tenZombie} xuat hien, {mauZombie} mau.");

dan--;
mauZombie -= SatThuong;
Console.WriteLine($"Doang! {tenZombie} con {mauZombie} mau, ban con {dan} vien.");

dan--;
mauZombie -= SatThuong;
Console.WriteLine($"Doang! {tenZombie} con {mauZombie} mau, ban con {dan} vien.");

dan--;
mauZombie -= SatThuong;
Console.WriteLine($"Doang! {tenZombie} con {mauZombie} mau, ban con {dan} vien.");

Console.WriteLine($"{tenZombie} guc! {ten} song sot qua dem {dem}.");
Console.WriteLine($"Con {dan} vien = {dan / BangDan} bang day va {dan % BangDan} vien le.");
dem++;
Console.WriteLine($"Mau: {mau}/{MauToiDa}\tDan: {dan}\tDem: {dem}");
