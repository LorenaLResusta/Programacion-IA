v <- read.csv("datos/viajes.csv")
v$hora <- substr(v$inicio, 1, 13)                       # "2026-03-10 08"
d <- aggregate(id ~ hora, data = v, FUN = length)       # viajes por hora
names(d)[2] <- "viajes"
d$h <- factor(as.integer(substr(d$hora, 12, 13)))
d$finde <- format(as.Date(substr(d$hora, 1, 10)), "%u") %in% c("6", "7")
m <- lm(viajes ~ h + finde, data = d)
cat("R2:", round(summary(m)$r.squared, 3), "\n")
print(round(coef(m)[c("(Intercept)", "h8", "findeTRUE")], 2))
