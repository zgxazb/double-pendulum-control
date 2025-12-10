# 鍙屽眰鍊掔珛鎽嗘帶鍒剁郴缁熶笌3D鍙鍖?
鏈」鐩疄鐜颁簡涓€涓弻灞傚€掔珛鎽嗙殑鐗╃悊妯″瀷銆佹帶鍒剁畻娉曞拰3D鍙鍖栫郴缁熴€傚弻灞傚€掔珛鎽嗘槸涓€涓粡鍏哥殑闈炵嚎鎬с€佹瑺椹卞姩銆佷笉绋冲畾绯荤粺锛屽父鐢ㄤ簬娴嬭瘯鎺у埗鐞嗚鍜岀畻娉曠殑鏈夋晥鎬с€?
## 椤圭洰缁撴瀯

- **double_pendulum_model.py**: 鍙屽眰鍊掔珛鎽嗙殑鐗╃悊妯″瀷锛屽寘鍚姸鎬佺┖闂磋〃绀哄拰鍔ㄥ姏瀛︽柟绋?- **controller.py**: 鎺у埗绯荤粺瀹炵幇锛屽寘鎷琍ID鎺у埗鍣ㄥ拰LQR鎺у埗鍣?- **double_pendulum_simulation.py**: 浠跨湡鐜锛岀敤浜庢ā鎷熺郴缁熻涓?- **visualizer.py**: 3D鍙鍖栨ā鍧楋紝浣跨敤Matplotlib杩涜瀹炴椂娓叉煋
- **requirements.txt**: 椤圭洰渚濊禆
- **.gitignore**: Git蹇界暐鏂囦欢閰嶇疆
- **README.md**: 椤圭洰璇存槑鏂囨。

## 绯荤粺鍔熻兘

### 鐗╃悊妯″瀷
- 瀹屾暣鐨勫弻灞傚€掔珛鎽嗗姩鍔涘鏂圭▼
- 鐘舵€佺┖闂磋〃绀猴紙浣嶇疆銆侀€熷害锛?- 鑰冭檻璐ㄩ噺銆侀暱搴︺€侀噸鍔涚瓑鍙傛暟

### 鎺у埗绠楁硶
- PID鎺у埗鍣紙姣斾緥-绉垎-寰垎锛?- LQR鎺у埗鍣紙绾挎€т簩娆¤皟鑺傚櫒锛?- 鍙垏鎹笉鍚屾帶鍒剁瓥鐣?
### 浠跨湡鍔熻兘
- 鏁板€肩Н鍒嗘眰瑙ｅ井鍒嗘柟绋?- 绯荤粺鐘舵€佽褰?- 鎵板姩娴嬭瘯

### 鍙鍖栫壒鎬?- 3D瀹炴椂娓叉煋
- 杩愬姩杞ㄨ抗杩借釜
- 鑳介噺鍙樺寲鏄剧ず
- 鐘舵€佹暟鎹彲瑙嗗寲

## 鎶€鏈爤

- **Python 3.8+**
- **NumPy**: 鏁板€艰绠楀拰鐭╅樀鎿嶄綔
- **SciPy**: 绉戝璁＄畻鍜屽井鍒嗘柟绋嬫眰瑙?- **Matplotlib**: 3D鍙鍖栧拰缁樺浘
- **鎺у埗鐞嗚搴?*: 鎻愪緵LQR绛夐珮绾ф帶鍒剁畻娉?
## 瀹夎鎸囧崡

1. 鍏嬮殕浠撳簱
   ```bash
   git clone https://github.com/zgxazb/double-pendulum-control.git
   cd double-pendulum-control
   ```

2. 鍒涘缓铏氭嫙鐜
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # 鎴?   venv\Scripts\activate  # Windows
   ```

3. 瀹夎渚濊禆
   ```bash
   pip install -r requirements.txt
   ```

## 浣跨敤璇存槑

### 鍩烘湰浠跨湡

```python
# 瀵煎叆蹇呰鐨勬ā鍧?from double_pendulum_model import DoublePendulum
from controller import PIDController
from double_pendulum_simulation import Simulation
from visualizer import Visualizer

# 鍒涘缓鐗╃悊妯″瀷
pendulum = DoublePendulum(m1=1.0, m2=1.0, l1=1.0, l2=1.0, g=9.81)

# 鍒涘缓鎺у埗鍣?controller = PIDController(kp=[10, 20, 5, 5], ki=[0.1, 0.1, 0.01, 0.01], kd=[2, 4, 1, 1])

# 鍒涘缓浠跨湡鐜
simulation = Simulation(pendulum, controller)

# 杩愯浠跨湡
states = simulation.run(t_end=10.0, dt=0.01)

# 鍙鍖栫粨鏋?visualizer = Visualizer()
visualizer.plot_3d_simulation(pendulum, states, dt=0.01)
```

### 鍒囨崲鎺у埗鍣?
```python
from controller import LQRController

# 鍒涘缓LQR鎺у埗鍣?Q = np.diag([10, 10, 1, 1])  # 鐘舵€佹潈閲嶇煩闃?R = np.diag([1, 1])  # 鎺у埗杈撳叆鏉冮噸鐭╅樀
lqr_controller = LQRController(pendulum, Q, R)

# 浣跨敤LQR鎺у埗鍣ㄨ繘琛屼豢鐪?simulation.controller = lqr_controller
states = simulation.run(t_end=10.0, dt=0.01)
```

### 娣诲姞鎵板姩

```python
# 鍦ㄧ壒瀹氭椂闂寸偣娣诲姞鎵板姩
disturbances = [(2.0, np.array([0.5, 0]))]  # 鍦╰=2.0s鏃跺湪绗竴涓叧鑺傛柦鍔?.5N路m鐨勫姏鐭?simulation.set_disturbances(disturbances)
states = simulation.run(t_end=10.0, dt=0.01)
```

## 鍙傛暟璇存槑

### 鐗╃悊鍙傛暟
- `m1`, `m2`: 涓や釜鎽嗘潌鐨勮川閲?(kg)
- `l1`, `l2`: 涓や釜鎽嗘潌鐨勯暱搴?(m)
- `g`: 閲嶅姏鍔犻€熷害 (m/s虏)
- `b1`, `b2`: 鍏宠妭闃诲凹绯绘暟 (鍙€?

### 鎺у埗鍙傛暟
- **PID鎺у埗鍣?*:
  - `kp`: 姣斾緥澧炵泭鍒楄〃 [kp_theta1, kp_theta2, kp_x1, kp_x2]
  - `ki`: 绉垎澧炵泭鍒楄〃 [ki_theta1, ki_theta2, ki_x1, ki_x2]
  - `kd`: 寰垎澧炵泭鍒楄〃 [kd_theta1, kd_theta2, kd_x1, kd_x2]

- **LQR鎺у埗鍣?*:
  - `Q`: 鐘舵€佹潈閲嶇煩闃?(4脳4)
  - `R`: 鎺у埗杈撳叆鏉冮噸鐭╅樀 (2脳2)

### 浠跨湡鍙傛暟
- `t_end`: 浠跨湡缁撴潫鏃堕棿 (s)
- `dt`: 鏃堕棿姝ラ暱 (s)
- `x0`: 鍒濆鐘舵€?[theta1, theta2, theta1_dot, theta2_dot]

## 鍙鍖栭€夐」

- 3D鍔ㄧ敾鏄剧ず
- 鐘舵€佽建杩瑰浘
- 鎺у埗鍔涚煩鍥?- 鑳介噺鍙樺寲鍥?- 鍙皟鑺傝瑙掑拰鎽勫儚鏈轰綅缃?
## 绯荤粺鍒嗘瀽

### 绋冲畾鎬у垎鏋?鍙屽眰鍊掔珛鎽嗘槸涓€涓嚜鐒朵笉绋冲畾绯荤粺锛岄渶瑕佷富鍔ㄦ帶鍒舵墠鑳戒繚鎸佸钩琛°€傛帶鍒剁畻娉曠殑璁捐闇€瑕佽€冭檻锛?
1. **骞宠　鐐瑰垎鏋?*锛氱郴缁熷湪绔栫洿鍚戜笂浣嶇疆鏈変竴涓笉绋冲畾骞宠　鐐?2. **鍙帶鎬у垎鏋?*锛氱郴缁熷湪骞宠　鐐归檮杩戞槸鍙帶鐨?3. **椴佹鎬у垎鏋?*锛氭帶鍒跺櫒瀵瑰弬鏁板彉鍖栧拰澶栭儴鎵板姩鐨勬姷鎶楀姏

### 鎬ц兘鎸囨爣
- 璋冭妭鏃堕棿锛氱郴缁熻揪鍒扮ǔ鎬佹墍闇€鏃堕棿
- 瓒呰皟閲忥細鏈€澶у亸绂诲钩琛′綅缃殑绋嬪害
- 绋虫€佽宸細骞宠　鍚庣殑浣嶇疆璇樊
- 鎶楁壈鎬э細瀵瑰閮ㄦ壈鍔ㄧ殑鎭㈠鑳藉姏

## 鎵╁睍鍔熻兘

- 娣诲姞鏇村浜や簰鍔熻兘锛堝鎵嬪姩鏂藉姞鎵板姩銆佸弬鏁拌皟鏁寸晫闈㈢瓑锛?- 浼樺寲鐗╃悊妯″瀷锛岃€冭檻鏇村鍥犵礌锛堝鎽╂摝銆佺┖姘旈樆鍔涚瓑锛?- 瀹炵幇绯荤粺杈ㄨ瘑鍔熻兘锛岃嚜鍔ㄨ皟鏁存ā鍨嬪弬鏁?
## 浣滆€?
ZGXAZB

## 璁稿彲璇?
鏈」鐩负绀轰緥浠ｇ爜锛屽彲鑷敱浣跨敤鍜屼慨鏀广€