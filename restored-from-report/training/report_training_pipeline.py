import os, re, sys, json, random, traceback
import numpy as np
import pandas as pd
import tensorflow as tf
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report, precision_recall_fscore_support, roc_curve, auc
# basic config
SEED = 42
random.seed(SEED); np.random.seed(SEED); tf.random.set_seed(SEED)
plt.rcParams['font.size'] = 11
print("TensorFlow version:", tf.__version__)
try:
    gpus = tf.config.experimental.list_physical_devices('GPU')
    for g in gpus: tf.config.experimental.set_memory_growth(g, True)
    print("GPU available:", len(gpus))
except: pass
BASE_IMG_DIR = '/tf/KYUH_data/64/'
IMG_SIZE = (96, 96)
CHANNELS = 1
BATCH_SIZE = 32
EPOCHS = 100
EARLY_STOP_PATIENCE = 40
MIN_TARGET = 600
MAX_CAP = 900
import matplotlib.pyplot as plt
import tensorflow as tf
import numpy as np
import os
import pandas as pd
# 전처리 함수 (Z-score / Min-Max) 
def load_image(path, method='zscore'):
    img = tf.io.read_file(path)
    img = tf.image.decode_image(img, channels=1, expand_animations=False)
    img = tf.image.resize(img, (96, 96))
    img = tf.image.convert_image_dtype(img, tf.float32)
    if method == 'zscore':
        mean, var = tf.nn.moments(img, axes=[0, 1])
        img = (img - mean) / tf.sqrt(var + 1e-7)
    elif method == 'minmax':
        img = (img - tf.reduce_min(img)) / (tf.reduce_max(img) - tf.reduce_min(img) + 1e-7)
    return img.numpy()
# 샘플 이미지 선택 =
sample_files = sorted([os.path.join(BASE_IMG_DIR, f)
                       for f in os.listdir(BASE_IMG_DIR)
                       if f.endswith(('.jpg', '.png'))])[:3]
# 결과 시각화 및 수치 요약
stats_data = []
fig, axes = plt.subplots(len(sample_files), 3, figsize=(9, 9))
for i, path in enumerate(sample_files):
    try:
        raw = tf.image.decode_image(tf.io.read_file(path), channels=1, expand_animations=False)
        z_img = load_image(path, method='zscore')
        m_img = load_image(path, method='minmax')
        # ---- 시각화 ----
        axes[i, 0].imshow(raw.numpy().squeeze(), cmap='gray')
        axes[i, 1].imshow(z_img.squeeze(), cmap='gray')
        axes[i, 2].imshow(m_img.squeeze(), cmap='gray')
        axes[i, 0].set_title("Original")
        axes[i, 1].set_title("Z-Score")
        axes[i, 2].set_title("Min-Max")
        for ax in axes[i]: ax.axis('off')
        # ---- 수치 계산 ----
        stats_data.append({
            "File": os.path.basename(path),
            "Original_mean": float(tf.reduce_mean(raw)),
            "Original_std": float(tf.math.reduce_std(tf.cast(raw, tf.float32))),
            "ZScore_mean": float(np.mean(z_img)),
            "ZScore_std": float(np.std(z_img)),
            "ZScore_min": float(np.min(z_img)),
            "ZScore_max": float(np.max(z_img)),
            "MinMax_mean": float(np.mean(m_img)),
            "MinMax_std": float(np.std(m_img)),
            "MinMax_min": float(np.min(m_img)),
            "MinMax_max": float(np.max(m_img)),
        })
    except Exception as e:
        print("Error:", path, e)
plt.tight_layout()
plt.show()
# ==== 정규화 통계 출력 ====
df_stats = pd.DataFrame(stats_data)
display(df_stats.round(4))
# ==== 평균 픽셀 분포 시각화 ====
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].hist(z_img.flatten(), bins=50, color='blue', alpha=0.7)
ax[0].set_title("Z-Score Pixel Distribution")
ax[1].hist(m_img.flatten(), bins=50, color='orange', alpha=0.7)
ax[1].set_title("Min-Max Pixel Distribution")
plt.tight_layout()
plt.show()
try:
    import tensorflow_addons as tfa
    HAS_TFA = True
    print("TensorFlow Addons loaded (for rotation).")
except:
    HAS_TFA = False
    print("TensorFlow Addons not found — rotation skipped safely.")
def roi_crop(img, top_ratio=0.3, bottom_ratio=0.2):
    h = tf.shape(img)[0]
    top = tf.cast(tf.cast(h, tf.float32) * top_ratio, tf.int32)
    bottom = tf.cast(tf.cast(h, tf.float32) * (1.0 - bottom_ratio), tf.int32)
    return img[top:bottom, :, :]
def simple_ops(img):
    img = tf.image.random_brightness(img, 0.15)
    img = tf.image.random_contrast(img, 0.9, 1.1)
    if HAS_TFA:
        angle = tf.random.uniform([], -30, 30) * np.pi / 180
        img = tfa.image.rotate(img, angle)
    if tf.random.uniform([]) < 0.5:
        img = tf.image.random_flip_left_right(img)
    return img
def augmix(img, mixture_width=3, mixture_depth=-1, alpha=0.4):
    ws = np.random.dirichlet([alpha] * mixture_width)
    m = np.random.beta(alpha, alpha)
    mix = tf.zeros_like(img)
    for i in range(mixture_width):
        depth = mixture_depth if mixture_depth > 0 else np.random.randint(1, 4)
        aug_img = img
        for _ in range(depth):
            aug_img = simple_ops(aug_img)
        mix += ws[i] * aug_img
    mixed = (1 - m) * img + m * mix
    return tf.clip_by_value(mixed, 0., 1.)
def safe_augment(img, use_augmix=True, use_roi=True):
    if use_augmix:
        img = augmix(img)
    else:
        img = simple_ops(img)
    if use_roi:
        img = roi_crop(img)
        img = tf.image.resize(img, IMG_SIZE)
    return img.numpy()
# 3-1️ AugMix + ROI Crop Visualization
sample_files = sorted([os.path.join(BASE_IMG_DIR, f)
                       for f in os.listdir(BASE_IMG_DIR)
                       if f.endswith(('.jpg','.png'))])[:4]
fig, axes = plt.subplots(len(sample_files), 2, figsize=(6, 10))
for i, path in enumerate(sample_files):
    try:
        img = load_image(path, method='zscore')
        aug = safe_augment(tf.convert_to_tensor(img))
        axes[i, 0].imshow(img.squeeze(), cmap='gray')
        axes[i, 1].imshow(aug.squeeze(), cmap='gray')
        axes[i, 0].set_title("Original (Full Skull)")
        axes[i, 1].set_title("AugMix + ROI Crop")
        axes[i, 0].axis('off'); axes[i, 1].axis('off')
    except Exception as e:
        print("Error:", path, e)
plt.tight_layout()
plt.show()
# 4️⃣ Class Definitions (4-class mode)
def get_class_names(mode='4class'):
    if mode == '4class':
        return ['Normal', 'Left', 'Right', 'Both']
    else:
        return [
            'Normal',
            'Left-Mucosal','Left-Air fluid','Left-Haziness',
            'Right-Mucosal','Right-Air fluid','Right-Haziness','Both'
        ]
class_names = get_class_names('4class')
num_classes = len(class_names)
print("Classes:", class_names)
def build_model(backbone='DenseNet121', num_classes=8):
    base = tf.keras.applications.DenseNet121(include_top=False, weights=None,
        input_shape=(IMG_SIZE[0], IMG_SIZE[1], CHANNELS))
    x = tf.keras.layers.GlobalAveragePooling2D()(base.output)
    x = tf.keras.layers.Dense(256, activation='relu')(x)
    x = tf.keras.layers.Dropout(0.5)(x)
    outputs = tf.keras.layers.Dense(num_classes, activation='softmax')(x)
    model = tf.keras.Model(base.input, outputs)
    print(f"Model built with {backbone}, parameters: {model.count_params()/1e6:.2f}M")
    return model
# 6️⃣ Dataset Loader (4-class version)
EXTS = {'.png','.jpg','.jpeg','.bmp','.tif','.tiff'}
def list_images(folder):
    return [f for f in sorted(os.listdir(folder)) if os.path.splitext(f)[1].lower() in EXTS]
def classify_files_4class(files):
    """
    파일명 예시: 00001234_1_0.png
    L=1, R=0 -> Left / L=0, R=2 -> Right / L>0,R>0 -> Both
    """
    PATTERN = re.compile(r'[_-]([0-3xX])[_-]([0-3xX])')
    buckets = {k: [] for k in class_names}
    for f in files:
        m = PATTERN.search(f)
        if not m:
            continue
        L, R = m.group(1).lower(), m.group(2).lower()
        L, R = (0 if L=='x' else int(L)), (0 if R=='x' else int(R))
        # 클래스 매핑
        if L==0 and R==0: idx = 0   # Normal
        elif L>0 and R==0: idx = 1  # Left
        elif L==0 and R>0: idx = 2  # Right
        else: idx = 3               # Both
        buckets[class_names[idx]].append(f)
    return buckets
def build_base_dataset(img_dir, method='zscore'):
    files = list_images(img_dir)
    buckets = classify_files_4class(files)
    original_counts = {k: len(v) for k,v in buckets.items()}
    dataset=[]
    rng=np.random.default_rng(SEED)
    for ci,cname in enumerate(class_names):
        samples=buckets[cname]
        n=len(samples)
        if n==0: continue
        if cname=='Normal':
            pick=rng.choice(samples,size=min(n,MAX_CAP),replace=False)
        else:
            rep=int(np.ceil(MIN_TARGET/max(1,n)))
            min_target = MIN_TARGET
            pick=(samples*rep)[:min_target]
        for fname in pick:
            p=os.path.join(img_dir,fname)
            try: img=load_image(p,method)
            except: continue
            img=tf.image.random_brightness(img,0.1)
            img=tf.image.random_contrast(img,0.9,1.1)
            dataset.append((img,tf.keras.utils.to_categorical(ci,num_classes)))
    X=np.array([d[0] for d in dataset],dtype=np.float32)
    y=np.array([d[1] for d in dataset],dtype=np.float32)
    augmented_counts={c:(y.argmax(1)==i).sum() for i,c in enumerate(class_names)}
    return X,y,original_counts,augmented_counts
X,y,orig,aug = build_base_dataset(BASE_IMG_DIR)
print("Original:", sum(orig.values()), " | After Augmentation:", sum(aug.values()))
df = pd.DataFrame({
    'Class': class_names,
    'Original': [orig.get(c,0) for c in class_names],
    'Augmented': [aug.get(c,0) for c in class_names]
})
display(df)
fig,axes = plt.subplots(1,2,figsize=(12,5))
axes[0].bar(df['Class'],df['Original']); axes[0].set_title("Original Data")
axes[1].bar(df['Class'],df['Augmented'],color='orange'); axes[1].set_title("After Augmentation")
for ax in axes:
    ax.set_xticklabels(class_names,rotation=30,ha='right')
    ax.set_ylabel("Count")
plt.tight_layout(); plt.show()
#7️ Train the Model
X_train,X_val,y_train,y_val=train_test_split(X,y,stratify=np.argmax(y,1),test_size=0.2,random_state=SEED)
ds_train=tf.data.Dataset.from_tensor_slices((X_train,y_train)).shuffle(4096).batch(BATCH_SIZE)
ds_val=tf.data.Dataset.from_tensor_slices((X_val,y_val)).batch(BATCH_SIZE)
def focal_loss(gamma=2.,alpha=None):
    def loss(y_true,y_pred):
        y_true=tf.cast(y_true,tf.float32)
        eps=tf.keras.backend.epsilon()
        y_pred=tf.clip_by_value(y_pred,eps,1.-eps)
        ce=-y_true*tf.math.log(y_pred)
        pt=tf.reduce_sum(y_true*y_pred,axis=1,keepdims=True)
        w=tf.pow(1.-pt,gamma)
        return tf.reduce_sum(w*ce,axis=1)
    return loss
model=build_model(num_classes=num_classes)
model.compile(optimizer='adam',loss=focal_loss(),metrics=['accuracy'])
cb=[tf.keras.callbacks.EarlyStopping(patience=EARLY_STOP_PATIENCE,restore_best_weights=True,monitor='val_loss'),
    tf.keras.callbacks.ReduceLROnPlateau(patience=6,factor=0.5,monitor='val_loss')]
hist=model.fit(ds_train,validation_data=ds_val,epochs=EPOCHS,callbacks=cb,verbose=1)
plt.figure(figsize=(8,4))
plt.plot(hist.history['accuracy'],label='Train Acc')
plt.plot(hist.history['val_accuracy'],label='Val Acc')
plt.title("Accuracy Curve"); plt.legend(); plt.grid(True); plt.show()
plt.figure(figsize=(8,4))
plt.plot(hist.history['loss'],label='Train Loss')
plt.plot(hist.history['val_loss'],label='Val Loss')
plt.title("Loss Curve"); plt.legend(); plt.grid(True); plt.show()
#8️ Evaluation (Confusion Matrix, PRF, ROC)
y_true=np.argmax(y_val,1)
y_pred_prob=model.predict(X_val)
y_pred=np.argmax(y_pred_prob,1)
acc=(y_pred==y_true).mean()*100
print(f"Validation Accuracy: {acc:.2f}%")
report=classification_report(y_true,y_pred,target_names=class_names)
print(report)
cm=confusion_matrix(y_true,y_pred)
plt.figure(figsize=(8,6))
plt.imshow(cm,cmap='Blues'); plt.title("Confusion Matrix")
plt.xlabel("Predicted"); plt.ylabel("True")
for i in range(num_classes):
    for j in range(num_classes):
        plt.text(j,i,str(cm[i,j]),ha='center',va='center',color='black')
plt.tight_layout(); plt.show()
prec,rec,f1,_=precision_recall_fscore_support(y_true,y_pred,labels=np.arange(num_classes))
x=np.arange(num_classes); bw=0.25
plt.figure(figsize=(10,5))
plt.bar(x-bw,prec,width=bw,label='Precision')
plt.bar(x,rec,width=bw,label='Recall')
plt.bar(x+bw,f1,width=bw,label='F1')
plt.xticks(x,class_names,rotation=30,ha='right'); plt.legend()
plt.title("Precision / Recall / F1 (Validation)")
plt.tight_layout(); plt.show()
# ROC
y_bin=tf.keras.utils.to_categorical(y_true,num_classes)
plt.figure(figsize=(8,6))
for i in range(num_classes):
    fpr,tpr,_=roc_curve(y_bin[:,i],y_pred_prob[:,i])
    plt.plot(fpr,tpr,label=f"{class_names[i]} (AUC={auc(fpr,tpr):.2f})")
plt.plot([0,1],[0,1],'k--'); plt.xlabel("False Positive Rate"); plt.ylabel("True Positive Rate")
plt.title("ROC Curve (One-vs-Rest)"); plt.legend(); plt.show()
#️9 Table-3-Style Metrics
TN,FP,FN,TP = confusion_matrix((y_true==0).astype(int),(y_pred==0).astype(int)).ravel()
sensitivity = TP / (TP + FN)
specificity = TN / (TN + FP)
metrics = pd.DataFrame({
    "Accuracy":[acc/100],
    "Sensitivity":[sensitivity],
    "Specificity":[specificity]
})
display(metrics)
metrics.to_csv("outputs/metrics_table3.csv",index=False)
print("Saved to outputs/metrics_table3.csv")
#10. Save Model + Meta
os.makedirs("outputs",exist_ok=True)
model.save("outputs/model.h5",include_optimizer=False)
meta={"img_size":IMG_SIZE,"channels":CHANNELS,"class_names":class_names}
json.dump(meta,open("outputs/model_meta.json","w"),indent=2)
print("Model and metadata saved under /outputs")
#  4-Class Model Comparison: DenseNet121 / ResNet50 / VGG16
import time
def build_model(backbone='DenseNet121', num_classes=4):
    if backbone == 'DenseNet121':
        base = tf.keras.applications.DenseNet121(include_top=False, weights=None,
                                                 input_shape=(IMG_SIZE[0], IMG_SIZE[1], CHANNELS))
    elif backbone == 'ResNet50':
        base = tf.keras.applications.ResNet50(include_top=False, weights=None,
                                              input_shape=(IMG_SIZE[0], IMG_SIZE[1], CHANNELS))
    elif backbone == 'VGG16':
        base = tf.keras.applications.VGG16(include_top=False, weights=None,
                                           input_shape=(IMG_SIZE[0], IMG_SIZE[1], CHANNELS))
    else:
        raise ValueError("Unsupported backbone:", backbone)
    x = tf.keras.layers.GlobalAveragePooling2D()(base.output)
    x = tf.keras.layers.Dense(256, activation='relu')(x)
    x = tf.keras.layers.Dropout(0.5)(x)
    outputs = tf.keras.layers.Dense(num_classes, activation='softmax')(x)
    model = tf.keras.Model(base.input, outputs)
    return model
# Focal Loss (same across models)
def focal_loss(gamma=2.):
    def loss(y_true,y_pred):
        y_true=tf.cast(y_true,tf.float32)
        eps=tf.keras.backend.epsilon()
        y_pred=tf.clip_by_value(y_pred,eps,1.-eps)
        ce=-y_true*tf.math.log(y_pred)
        pt=tf.reduce_sum(y_true*y_pred,axis=1,keepdims=True)
        w=tf.pow(1.-pt,gamma)
        return tf.reduce_sum(w*ce,axis=1)
    return loss
# Train & Evaluate for multiple backbones
backbones = ['DenseNet121', 'ResNet50', 'VGG16']
results = []
for bname in backbones:
    print(f"\n🔹 Training {bname} ...")
    model = build_model(backbone=bname, num_classes=num_classes)
    model.compile(optimizer='adam', loss=focal_loss(), metrics=['accuracy'])
    start = time.time()
    hist = model.fit(ds_train, validation_data=ds_val,
                     epochs=EPOCHS, callbacks=cb, verbose=0)
    elapsed = time.time() - start
    # Evaluate
    y_pred_prob = model.predict(X_val)
    y_pred = np.argmax(y_pred_prob,1)
    y_true = np.argmax(y_val,1)
    acc = (y_pred==y_true).mean()*100
    prec,rec,f1,_ = precision_recall_fscore_support(y_true,y_pred,average='weighted')
    y_bin = tf.keras.utils.to_categorical(y_true,num_classes)
    aucs=[]
    for i in range(num_classes):
        fpr,tpr,_=roc_curve(y_bin[:,i],y_pred_prob[:,i])
        aucs.append(auc(fpr,tpr))
    mean_auc=np.mean(aucs)
    results.append({
        "Backbone": bname,
        "Accuracy": acc,
        "Precision": prec,
        "Recall": rec,
        "F1": f1,
        "Mean AUC": mean_auc,
        "Train Time (min)": elapsed/60
    })
# Summary Table2 3ㅂ`ㄷ
res_df = pd.DataFrame(results)
display(res_df)
# Visualization
plt.figure(figsize=(8,5))
plt.bar(res_df['Backbone'], res_df['Accuracy'], label='Accuracy')
plt.plot(res_df['Backbone'], res_df['F1']*100, marker='o', label='F1 x100', color='orange')
plt.plot(res_df['Backbone'], res_df['Mean AUC']*100, marker='s', label='AUC x100', color='green')
plt.title("4-Class Backbone Comparison")
plt.ylabel("Score (%)")
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()
# Save summary
os.makedirs("outputs", exist_ok=True)
res_df.to_csv("outputs/backbone_comparison_4class.csv", index=False)
print("📊 Saved comparison to outputs/backbone_comparison_4class.csv")