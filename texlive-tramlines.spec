%global tl_name tramlines
%global tl_revision 71842

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1.1
Release:	%{tl_revision}.1
Summary:	A package for creating tramlines (lines above and below a title used by lawye...
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/tramlines
License:	lppl1.3c cc-by-sa-3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tramlines.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tramlines.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package automatically creates tramlines (lines above and below a
title used by lawyers in the UK and the Commonwealth).

